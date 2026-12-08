"""Tests for caroline.io."""

from unittest import mock

import numpy as np
import pandas as pd
import pytest
import xarray as xr

# caroline.io reads the CAROLINE configuration at import time, which is not available outside an installation.
with mock.patch("caroline.config.get_config", return_value={}):
    from caroline.io import check_zarr_writing


def make_stack(dates: list[str], nr_azimuth: int = 4, nr_range: int = 3) -> xr.Dataset:
    """Create a small stack similar to `cropped_data` in merge-to-stack-python.py."""
    rng = np.random.default_rng(42)
    shape = (nr_azimuth, nr_range, len(dates))
    return xr.Dataset(
        {
            "real": (("azimuth", "range", "time"), rng.random(shape, dtype=np.float32)),
            "imag": (("azimuth", "range", "time"), rng.random(shape, dtype=np.float32)),
        },
        coords={
            "azimuth": np.arange(nr_azimuth),
            "range": np.arange(nr_range),
            "time": pd.to_datetime(dates),
        },
    )


EXISTING_DATES = ["2024-01-01", "2024-01-13", "2024-01-25"]


@pytest.fixture
def existing_zarr(tmp_path) -> str:
    """Write a stack to a Zarr store, as a previous run of merge-to-stack-python.py would."""
    zarr_path = str(tmp_path / "stack.zarr")
    make_stack(EXISTING_DATES).to_zarr(zarr_path, mode="w", zarr_format=2)
    return zarr_path


def test_no_existing_zarr(tmp_path):
    """First run: no Zarr store yet, so a new store should be created."""
    ds = make_stack(EXISTING_DATES)
    flag_appendable, flag_identical, nr_new_images = check_zarr_writing(str(tmp_path / "stack.zarr"), ds)
    assert flag_appendable is False
    assert flag_identical is False
    assert nr_new_images is None


def test_identical_time_coords(existing_zarr):
    """Rerun without new images: writing should be skipped."""
    ds = make_stack(EXISTING_DATES)
    flag_appendable, flag_identical, nr_new_images = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable is False
    assert flag_identical is True
    assert nr_new_images == 0


def test_same_size_different_time_coords(existing_zarr):
    """Same number of images but different dates: neither skip nor append, so overwrite."""
    ds = make_stack(["2024-01-01", "2024-01-13", "2024-02-06"])
    flag_appendable, flag_identical, nr_new_images = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable is False
    assert flag_identical is False
    assert nr_new_images == 0


@pytest.mark.parametrize("new_dates", [["2024-02-06"], ["2024-02-06", "2024-02-18"]])
def test_appendable(existing_zarr, new_dates):
    """New acquisitions after the existing ones: append."""
    ds = make_stack(EXISTING_DATES + new_dates)
    flag_appendable, flag_identical, nr_new_images = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable is True
    assert flag_identical is False
    assert nr_new_images == len(new_dates)


def test_appended_zarr_matches_stack(existing_zarr):
    """Appending as in merge-to-stack-python.py gives the full stack in the Zarr store."""
    ds = make_stack(EXISTING_DATES + ["2024-02-06"])
    flag_appendable, _, nr_new_images = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable
    ds.isel(time=slice(-nr_new_images, None)).to_zarr(existing_zarr, mode="a", append_dim="time", zarr_format=2)
    np.testing.assert_array_equal(xr.open_zarr(existing_zarr)["time"].values, ds["time"].values)


def test_new_image_in_the_middle(existing_zarr):
    """A new acquisition between existing dates cannot be appended, so overwrite."""
    ds = make_stack(["2024-01-01", "2024-01-07", "2024-01-13", "2024-01-25"])
    flag_appendable, flag_identical, nr_new_images = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable is False
    assert flag_identical is False
    assert nr_new_images == 1


def test_duplicate_time_after_append(existing_zarr):
    """The last date is duplicated after appending: time would not be unique, so overwrite."""
    ds = make_stack(["2024-01-01", "2024-01-13", "2024-01-25", "2024-01-25"])
    flag_appendable, _, _ = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable is False

@pytest.mark.parametrize("extra_diff_dates", [[], ["2024-03-16"]])
def test_fewer_images_raises(existing_zarr, extra_diff_dates):
    """Fewer images than the existing, even with a new date, would lose data, so an error is raised."""
    ds = make_stack(EXISTING_DATES[:1] + extra_diff_dates)
    with pytest.raises(ValueError, match="data loss"):
        check_zarr_writing(existing_zarr, ds)
