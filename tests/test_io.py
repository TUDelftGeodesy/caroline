"""Tests for caroline.io."""

from unittest import mock

import numpy as np
import pandas as pd
import pytest
import xarray as xr

# caroline.io reads the CAROLINE configuration at import time, which is not available outside an installation.
with mock.patch("caroline.config.get_config", return_value={}):
    from caroline.io import check_zarr_writing


# Chunking of the stack, as merge-to-stack-python.py chunks `cropped_data` before writing.
CHUNKS = {"azimuth": 2, "range": 3, "time": 2}


def make_stack(
    dates: list[str], nr_azimuth: int = 4, nr_range: int = 3, chunks: dict[str, int] | None = CHUNKS
) -> xr.Dataset:
    """Create a small stack similar to `cropped_data` in merge-to-stack-python.py.

    With `chunks=None` the stack is not chunked (numpy-backed).
    """
    rng = np.random.default_rng(42)
    shape = (nr_azimuth, nr_range, len(dates))
    ds = xr.Dataset(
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
    return ds if chunks is None else ds.chunk(chunks)


EXISTING_DATES = ["2024-01-01", "2024-01-13", "2024-01-25"]


@pytest.fixture
def existing_zarr(tmp_path) -> str:
    """Write a stack to a Zarr store, as a previous run of merge-to-stack-python.py would."""
    zarr_path = str(tmp_path / "stack.zarr")
    make_stack(EXISTING_DATES).to_zarr(zarr_path, mode="w", zarr_format=2)
    return zarr_path


def test_no_existing_zarr(tmp_path):
    """First run: no Zarr store yet, so all images are new and a new store should be created."""
    ds = make_stack(EXISTING_DATES)
    flag_appendable, nr_new_images = check_zarr_writing(str(tmp_path / "stack.zarr"), ds)
    assert flag_appendable is False
    assert nr_new_images == len(EXISTING_DATES)


def test_identical_time_coords(existing_zarr):
    """Rerun without new images: writing should be skipped."""
    ds = make_stack(EXISTING_DATES)
    flag_appendable, nr_new_images = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable is False
    assert nr_new_images == 0


@pytest.mark.parametrize("new_dates", [["2024-02-06"], ["2024-02-06", "2024-02-18"]])
def test_appendable(existing_zarr, new_dates):
    """New acquisitions after the existing ones: append."""
    ds = make_stack(EXISTING_DATES + new_dates)
    flag_appendable, nr_new_images = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable is True
    assert nr_new_images == len(new_dates)


def test_appended_zarr_matches_stack(existing_zarr):
    """Appending the new images gives the full stack in the Zarr store."""
    ds = make_stack(EXISTING_DATES + ["2024-02-06"])
    flag_appendable, nr_new_images = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable is True
    ds.isel(time=slice(-nr_new_images, None)).to_zarr(existing_zarr, mode="a", append_dim="time", zarr_format=2)
    np.testing.assert_array_equal(xr.open_zarr(existing_zarr)["time"].values, ds["time"].values)


@pytest.mark.parametrize(
    "dates",
    [
        ["2024-01-01", "2024-01-07", "2024-01-13", "2024-01-25"],  # new image in the middle
        ["2023-12-20", "2024-01-01", "2024-01-13", "2024-01-25"],  # new image before the first one
        ["2024-01-01", "2024-01-07", "2024-01-13", "2024-01-25", "2024-02-06"],  # in the middle and at the end
    ],
)
def test_not_appendable_rewrite(existing_zarr, dates):
    """New images not all after the existing ones: cannot append, so rewrite all images."""
    ds = make_stack(dates)
    flag_appendable, nr_new_images = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable is False
    assert nr_new_images == len(dates) - len(EXISTING_DATES)


@pytest.mark.parametrize("extra_diff_dates", [[], ["2024-03-16"]])
def test_fewer_images_raises(existing_zarr, extra_diff_dates):
    """Fewer images than the existing, even with a new date, would lose data, so an error is raised."""
    ds = make_stack(EXISTING_DATES[:1] + extra_diff_dates)
    with pytest.raises(ValueError, match="data loss"):
        check_zarr_writing(existing_zarr, ds)


@pytest.mark.parametrize(
    "dates",
    [
        ["2024-01-01", "2024-01-13", "2024-02-06"],  # same number of images, one existing replaced
        ["2024-01-01", "2024-01-13", "2024-02-06", "2024-02-18"],  # more images, one existing missing
    ],
)
def test_missing_existing_images_raises(existing_zarr, dates):
    """An existing image missing from ds would be lost, even if ds is not smaller, so an error is raised."""
    ds = make_stack(dates)
    with pytest.raises(ValueError, match="data loss"):
        check_zarr_writing(existing_zarr, ds)


@pytest.mark.parametrize(
    "chunks",
    [
        {"azimuth": 1, "range": 3, "time": 2},  # different azimuth chunks
        {"azimuth": 2, "range": 1, "time": 2},  # different range chunks
        {"azimuth": 4, "range": 2, "time": 2},  # different azimuth and range chunks
        None,  # not chunked
    ],
)
@pytest.mark.parametrize(
    "dates",
    [
        EXISTING_DATES + ["2024-02-06"],  # appendable if the chunking were the same
        EXISTING_DATES,  # no new images
        ["2024-01-01", "2024-01-13", "2024-02-06"],  # would raise for data loss if the chunking were the same
    ],
)
def test_different_spatial_chunks_rewrite(existing_zarr, chunks, dates):
    """Spatial chunking differs from the existing Zarr store: rewrite all images, without data loss check."""
    ds = make_stack(dates, chunks=chunks)
    flag_appendable, nr_new_images = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable is False
    assert nr_new_images == len(dates)


def test_different_time_chunks_appendable(existing_zarr):
    """Only the spatial chunking must match: a different time chunking still allows appending."""
    ds = make_stack(EXISTING_DATES + ["2024-02-06"], chunks={"azimuth": 2, "range": 3, "time": 1})
    flag_appendable, nr_new_images = check_zarr_writing(existing_zarr, ds)
    assert flag_appendable is True
    assert nr_new_images == 1
