"""Instantaneous-state InSAR (ISI) estimation: arc generation, initialization and near-real-time update.

One run of this script does, as far as they are not done yet:

1. arc generation, ``arc_generation()``: PS selection and first-order network -> ``stm_pnts`` and
   ``stm_arcs`` (only if they do not exist yet, or ``rebuild_network = True``);
2. ``isi_processing()``, initialization (once, as soon as the SLC zarr has ``init_len`` images):
   ``stm_arcs_init`` with ``init_len`` epochs;
3. ``isi_processing()``, near-real-time update: every image of the latest SLC zarr that is not yet in
   ``stm_arcs_update`` is processed.

Run it once after every new image (for example from a scheduler). To start the estimation again,
delete ``stm_arcs_init`` and ``stm_arcs_update`` (they are removed automatically when the arcs are
generated again).
"""

import logging
import os
import shutil
import socket
from datetime import datetime

import numpy as np
import sarxarray
import xarray
from dask.distributed import Client
from dask_jobqueue import SLURMCluster
from depsi.classification import network_stm_selection, ps_selection
from depsi.io import read_slc_stack
from depsi.network import form_network
from depsi.point_quality import detect_side_lobes
from depsi.transformations import radar_to_latlonh
from depsi.utils import add_stm_time_deltas, crop_slc_spacetime, stm_compute_single_time_differences
from depsi.viewing_geometry import add_cross_range, add_local_viewing_geometry
from isi.init_run import read_slc_epochs, run_initialization, save_stm
from isi.temperature import get_temperature
from isi.update_run import run_nrt_update

from caroline.config import get_config

CONFIG = get_config()
JOB_DEFINITIONS = get_config(f"{CONFIG['CAROLINE_INSTALL_DIRECTORY']}/config/job-definitions.yaml", flatten=False)

# Make a logger to log the stages of processing
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
ch = logging.StreamHandler()  # create console handler
ch.setLevel(logging.INFO)
logger.addHandler(ch)

# ############## INPUT VARIABLES

rebuild_network = False  # True: generate the arcs again even if stm_pnts / stm_arcs exist

slc_path = "**zarr_directory**/**zarr_filename**.zarr"

# Crop in space
aoi_file = "**general:shape-file:directory**/**general:shape-file:aoi-name**_shape.shp"

# metadata
metadata_path = "**metadata_file**"
metadata_type = "**metadata_driver**"
satellite = "**general:input-data:sensor**".lower()
track = int("**track**".lstrip("0"))
direction = "**asc_dsc**"

# Crop in time
first_date = datetime(int("**start_date_year**"), int("**start_date_month**"), int("**start_date_day**"))
last_date = datetime(int("**end_date_year**"), int("**end_date_month**"), int("**end_date_day**"))

mother_epoch = datetime(int("**mother_date_year**"), int("**mother_date_month**"), int("**mother_date_day**"))

# PS selection method
ps_selection_method = "**isi:isi-settings:ps-selection:method**"
threshold = float("**isi:isi-settings:ps-selection:threshold**")
chunks_ps_selection = int("**isi:isi-settings:ps-selection:chunk-size**")
start_date_ps_selection = None
end_date_ps_selection = None

# Sidelobes
do_sidelobe_detection = True if "**isi:isi-settings:sidelobe-detection:do-sidelobe-detection**" == "True" else False
max_pixel_dist = int("**isi:isi-settings:sidelobe-detection:maximum-pixel-distance**")
min_correlation = float("**isi:isi-settings:sidelobe-detection:minimum-correlation**")

# Network formation
network_crs = "**isi:isi-settings:network-formation:coordinate-reference-system:type**"
network_x_crds = "**isi:isi-settings:network-formation:coordinate-reference-system:x-label**"
network_y_crds = "**isi:isi-settings:network-formation:coordinate-reference-system:y-label**"
min_point_distance = int("**isi:isi-settings:network-formation:arc-settings:minimum-length**")  # meters
max_arc_length = float("**isi:isi-settings:network-formation:arc-settings:maximum-length**")  # degrees (lat/lon)
network_formation_method = "**isi:isi-settings:network-formation:network-settings:method**"
min_network_links = int("**isi:isi-settings:network-formation:network-settings:minimum-links**")
network_partition_number = int("**isi:isi-settings:network-formation:network-settings:partition-number**")
network_dphase_method = "**isi:isi-settings:network-formation:network-settings:dphase-method**"

# Viewing geometry
orbit_mode = "**isi:isi-settings:viewing-geometry:orbit:mode**"
orbit_resolution = float("**isi:isi-settings:viewing-geometry:orbit:resolution**")
orbit_file = "**caroline_plugins_directory**/DePSI/**isi:isi-settings:viewing-geometry:orbit:filename**"

# zarr export (stm_network_pnts, stm_network_arcs)
stm_network_pnts_path = (
    f"**output_path**/**isi:general:AoI-name**_{satellite.lower()}_{direction}_{track:0>3d}_stm_pnts"
)
stm_network_arcs_path = (
    f"**output_path**/**isi:general:AoI-name**_{satellite.lower()}_{direction}_{track:0>3d}_stm_arcs"
)

# zarr export (initialization and near-real-time update of the arcs)
stm_init_path = f"**output_path**/**isi:general:AoI-name**_{satellite.lower()}_{direction}_{track:0>3d}_stm_arcs_init"
stm_update_path = (
    f"**output_path**/**isi:general:AoI-name**_{satellite.lower()}_{direction}_{track:0>3d}_stm_arcs_update"
)

# Temperature: csv with columns date,temperature (one row per day)
temperature_csv = "**isi:isi-settings:temperature:csv-file-csv-mode**"
if temperature_csv == "None":
    temperature_csv = None
temperature_option = "**isi:isi-settings:temperature:mode**"  # "csv" (default): read the csv;
# "nl": add missing days from weather_file (KNMI);
# "sg": download missing days from data.gov.sg (Singapore)
weather_file = (
    "**caroline_contextual_data_directory**/knmi-weather-data/knmi-weather-data-"
    "**isi:isi-settings:temperature:station-code-nl-mode**-latest.txt"
)  # only for temperature_option = "nl"

# only for "sg": local copy of the station records excel (None = download)
station_file = "**isi:isi-settings:temperature:station-file-sg-mode**"
if station_file == "None":
    station_file = None

# Initialization
init_len = int(
    "**isi:isi-settings:initialization:length**"
)  # number of epochs (from the start) used for the initialization

# variable (space, time) from which NAD/NMAD and the phase sigma are computed
init_key_quality = "**isi:isi-settings:initialization:quality:key**"
quality_method = (
    "**isi:isi-settings:initialization:quality:method**"  # "nad" or "nmad": measure converted to the phase noise
)
arc_mode = "**isi:isi-settings:initialization:arc-mode**"  # "network" (arcs of stm_arcs), "reference", "all"
lambda_method = int(
    "**isi:isi-settings:initialization:lambda-method**"
)  # 1 ILS, 2 rounding, 3 bootstrapping, 4 PAR, 5 ILS + ratio test
init_sigma_offset = float("**isi:isi-settings:stochastic-model:initialization:sigma-values:offset**")  # m
init_sigma_vel = float("**isi:isi-settings:stochastic-model:initialization:sigma-values:velocity**")  # m/yr
init_sigma_cr = float(
    "**isi:isi-settings:stochastic-model:initialization:sigma-values:cross-range**"
)  # m, cross-range position
init_sigma_ther = float(
    "**isi:isi-settings:stochastic-model:initialization:sigma-values:thermal**"
)  # m per unit of temperature

# Update
sigma_vel_isi = float(
    "**isi:isi-settings:stochastic-model:update:smoothness-doublet:instantaneous-velocity-sigma**"
)  # m/yr, predefined std of the instantaneous velocity
corr_time_days = int(
    "**isi:isi-settings:stochastic-model:update:smoothness-doublet:correlation-time**"
)  # days, correlation length of the velocity
n_jobs = 1
end_date = None  # None: use all images of the zarr; a date (e.g. "2020-06-01") replays the processing up to it


def arc_generation(
    slc_path,
    aoi_file,
    metadata_path,
    metadata_type,
    satellite,
    track,
    direction,
    first_date,
    last_date,
    mother_epoch,
    ps_selection_method,
    threshold,
    chunks_ps_selection,
    start_date_ps_selection,
    end_date_ps_selection,
    network_crs,
    network_x_crds,
    network_y_crds,
    min_point_distance,
    max_arc_length,
    network_formation_method,
    min_network_links,
    network_partition_number,
    network_dphase_method,
    orbit_mode,
    orbit_resolution,
    orbit_file,
    stm_network_pnts_path,
    stm_network_arcs_path,
):
    """Generate the arcs: build the first-order network and save stm_pnts and stm_arcs.

    Reads the SLC stack, crops it, selects the point scatterers, forms the single differences, adds the geocoding, local
    incidence angle and cross-range-to-phase factor, removes the mother epoch, selects the network points and forms the
    arcs between them.

    Parameters
    ----------
    slc_path : str
        Path of the SLC zarr.
    aoi_file : str
        Path of the shapefile of the area of interest.
    metadata_path : str
        Path of the metadata (.res or .json) file.
    metadata_type : str
        "doris5", "doris4" or "snap".
    satellite : str
        Satellite name, for example "s1".
    track : int
        Track number, for example 37.
    direction : str
        Orbit direction, "asc" or "dsc".
    first_date, last_date : datetime
        First and last date of the images used.
    mother_epoch : datetime
        Date of the mother image of the single differences.
    ps_selection_method : str
        Point selection method, for example "nad".
    threshold : float
        Threshold of the point selection method.
    chunks_ps_selection : int
        Chunk size of the point selection output.
    start_date_ps_selection, end_date_ps_selection : datetime or None
        Period used for point selection (None: all images).
    network_crs : str
        Coordinates used for network point selection,
        "radar" or "geographic".
    network_x_crds, network_y_crds : str
        Names of the x and y coordinates of the network point
        selection.
    min_point_distance : float
        Minimum distance between two network points in meters.
    max_arc_length : float
        Maximum length of an arc in degrees (lat/lon).
    network_formation_method : str
        Network formation method, for example "redundant".
    min_network_links : int
        Minimum number of arcs per network point.
    network_partition_number : int
        Number of partitions of the network formation.
    network_dphase_method : str
        How the phase difference of an arc is computed.
    orbit_mode : str
        Acquisition mode for the viewing geometry.
    orbit_resolution : float
        Orbit resolution of the viewing geometry computation.
    orbit_file : str
        Path of the DRaMA orbit configuration file.
    stm_network_pnts_path, stm_network_arcs_path : str
        Paths of the output zarr stores of the network points
        and arcs.

    Returns
    -------
    None
        stm_pnts and stm_arcs are written to the specified
        output paths using zarr format 2.
    """
    # 0. Read metadata
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Reading Metadata...")
    metadata = sarxarray.read_metadata(
        metadata_path,
        driver=metadata_type,
    )

    # Reconstruct the wavelength from the radar frequency if needed
    if not isinstance(metadata.get("wavelength"), float):
        if isinstance(metadata.get("radar_frequency"), float):
            metadata["wavelength"] = 299792458.0 / metadata["radar_frequency"]
        else:
            raise ValueError("Wavelength is missing from metadata and cannot " "be reconstructed from frequency!")

    # 1. Project setup
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Reading SLC stack...")
    slcs = read_slc_stack(slc_path)
    slcs = slcs.drop_encoding()

    # 2. Scatterer selection
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Start cropping...")
    cropped_slcs = crop_slc_spacetime(
        slcs,
        aoi_filename=aoi_file,
        start_date=first_date,
        end_date=last_date,
    )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Starting PS selection...")
    stm = ps_selection(
        cropped_slcs,
        method=ps_selection_method,
        threshold=threshold,
        ps_selection_start_date=start_date_ps_selection,
        ps_selection_end_date=end_date_ps_selection,
        output_chunks=chunks_ps_selection,
        mem_persist=False,
    )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " f"Selected {stm.sizes['space']} PS.")

    if stm.sizes["space"] == 0:
        raise ValueError("No persistent scatterers were selected.")

    # 3. Single differences and temporal baseline
    logger.info(
        f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Computing single differences and temporal baseline..."
    )

    stm = stm_compute_single_time_differences(
        stm,
        single_difference_mother=mother_epoch,
    )
    stm = add_stm_time_deltas(stm)

    stm = stm.assign(
        {
            "temporal_baseline": (
                ["time"],
                stm.years_since_first_img.values - stm.years_since_first_img.sel(time=stm.ps_sd_mother).values,
            )
        }
    )

    # 4. Sidelobe removal
    if do_sidelobe_detection:
        logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Removing sidelobes...")

        side_lobes_array, _ = detect_side_lobes(
            stm,
            max_pixel_dist,
            min_correlation,
            "sd_complex",
            "sd_amplitude_unnormalized",
        )

        mask_sidelobes = np.ones(
            stm.sizes["space"],
            dtype=bool,
        )
        mask_sidelobes[side_lobes_array] = False

        n_removed = np.sum(~mask_sidelobes)

        if n_removed > 0:
            stm = stm.isel(space=mask_sidelobes)

        logger.info(
            f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} "
            f"Removed {n_removed} sidelobes from the STM, "
            f"{stm.sizes['space']} remain."
        )

    else:
        logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Skipping sidelobe detection...")

    if stm.sizes["space"] < 2:
        raise ValueError("Insufficient scatterers remaining for network formation.")

    # 5. Geocoding
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Starting geocoding...")

    stm = stm.assign_attrs({"wavelength": metadata["wavelength"]})

    latlonh = radar_to_latlonh(
        azimuth_coords=stm.azimuth.values,
        range_coords=stm.range.values,
        elevation=stm.h.values,
        metadata=metadata,
    )

    stm["lat"].data = latlonh[0].flatten()
    stm["lon"].data = latlonh[1].flatten()
    stm["h"].data = latlonh[2].flatten()

    # 6. Local viewing geometry and cross range
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Adding local viewing geometry and cross range...")

    stm = add_local_viewing_geometry(
        stm=stm,
        orbit_config_file=orbit_file,
        orbit_res=orbit_resolution,
        orbit_mode=orbit_mode,
        orbit=f"{satellite}_{direction}_t{track:0>3d}",
    )

    stm = add_cross_range(stm)

    # 7. Remove mother epoch
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Removing mother from network STM...")

    mother_epoch_indices = np.flatnonzero(stm.time.values == stm.sel(time=stm.ps_sd_mother).time.values)

    if len(mother_epoch_indices) != 1:
        raise ValueError("Expected exactly one mother epoch in the STM, " f"but found {len(mother_epoch_indices)}.")

    mother_epoch_index = mother_epoch_indices[0]

    non_mother = np.ones(
        stm.sizes["time"],
        dtype=bool,
    )
    non_mother[mother_epoch_index] = False

    stm_without_mother_epoch = stm.isel(time=non_mother)

    if stm_without_mother_epoch.sizes["time"] == 0:
        raise ValueError("No epochs remaining after removing the mother epoch.")

    # Ensure that time is contained within a single Dask chunk.
    # Use explicit spatial chunk sizes to avoid irregular chunks.
    stm_without_mother_epoch = stm_without_mother_epoch.chunk(
        {
            "time": -1,
            "space": chunks_ps_selection,
        }
    )

    # 8. First-order network point selection
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Selecting first-order network points...")

    stm_network_pnts = network_stm_selection(
        stm=stm_without_mother_epoch,
        min_dist=min_point_distance,
        crs=network_crs,
        azimuth_spacing=metadata["azimuth_pixel_spacing"],
        range_spacing=metadata["range_pixel_spacing"],
        sortby_var="time_selection_" + ps_selection_method,
        x_var=network_x_crds,
        y_var=network_y_crds,
        include_index=None,
    )

    if stm_network_pnts.sizes["space"] < 2:
        raise ValueError("Insufficient points selected for the first-order network.")

    stm_network_pnts = stm_network_pnts.chunk(
        {
            "time": -1,
            "space": 1000,
        }
    )

    # 9. First-order network formation
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Forming first-order network...")

    stm_network_arcs = form_network(
        stm_network_pnts,
        key_phase="sd_phase",
        key_h2ph="h2ph",
        key_Btemporal="temporal_baseline",
        max_length=max_arc_length,
        key_xcrds="lon",
        key_ycrds="lat",
        network_method=network_formation_method,
        min_links=min_network_links,
        num_partitions=network_partition_number,
        dphase_method=network_dphase_method,
    )

    logger.info(
        f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} "
        "Formed first-order network with "
        f"{stm_network_pnts.sizes['space']} points and "
        f"{stm_network_arcs.sizes['space']} arcs."
    )

    if stm_network_arcs.sizes["space"] == 0:
        raise ValueError("No arcs were formed.")

    # 10. Explicit evaluation of network output
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Computing network output...")

    stm_network_pnts = stm_network_pnts.compute()
    stm_network_arcs = stm_network_arcs.compute()

    # 11. Export point STM
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Saving point STM...")

    stm_network_pnts = stm_network_pnts.drop_encoding()
    stm_network_pnts = stm_network_pnts.chunk(
        {
            "time": -1,
            "space": 1000,
        }
    )

    stm_network_pnts.to_zarr(
        stm_network_pnts_path,
        mode="w",
        zarr_format=2,
    )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Point STM Saved!")

    # 12. Export arc STM
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Saving arc STM...")

    stm_network_arcs = stm_network_arcs.drop_encoding()
    stm_network_arcs = stm_network_arcs.chunk(
        {
            "time": -1,
            "space": 1000,
        }
    )

    stm_network_arcs.to_zarr(
        stm_network_arcs_path,
        mode="w",
        zarr_format=2,
    )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} " "Arc STM Saved!")

    slcs.close()


def isi_processing(
    stm_network_pnts_path,
    stm_network_arcs_path,
    stm_init_path,
    stm_update_path,
    slc_path,
    temperature_csv,
    temperature_option,
    weather_file,
    station_file,
    init_len,
    init_key_quality,
    quality_method,
    arc_mode,
    lambda_method,
    init_sigma_offset,
    init_sigma_vel,
    init_sigma_cr,
    init_sigma_ther,
    sigma_vel_isi,
    corr_time_days,
    n_jobs,
    end_date,
):
    """ISI processing: initialize the arcs (once) and process all epochs of the SLC zarr not yet in the STM.

    The epochs are read from the latest SLC zarr (network points only). If no initialization exists
    yet and the zarr has at least ``init_len`` epochs, the arcs are initialized with the first
    ``init_len`` epochs. Then every later epoch is processed (time update and measurement update per
    epoch, starting from the last stored state of every arc) and ``stm_arcs_update`` is saved with the
    new epochs appended. Nothing is written if there is no new epoch.

    Parameters
    ----------
    stm_network_pnts_path, stm_network_arcs_path : str
        Paths of the zarr stores of the network points and arcs (from :func:`arc_generation`).
    stm_init_path, stm_update_path : str
        Paths of the zarr stores of the initialization and of the update STM (read if they exist,
        written by this function).
    slc_path : str
        Path of the SLC zarr that gets a new image with every acquisition.
    temperature_csv : str
        Path of the temperature csv (columns date, temperature).
    temperature_option : {"csv", "nl", "sg"}
        How missing dates of the csv are obtained ("csv": only read the file).
    weather_file : str or None
        KNMI weather file, only for ``temperature_option="nl"``.
    station_file : str or None
        Station records excel, only for ``temperature_option="sg"`` (None: download).
    init_len : int
        Number of epochs (from the start) used for the initialization.
    init_key_quality : str
        Variable (space, time) from which NAD / NMAD are computed (the amplitude).
    quality_method : {"nad", "nmad"}
        Quality measure that is converted to the phase noise.
    arc_mode : {"network", "reference", "all"}
        Where the arcs come from ("network" = ``stm_arcs``).
    lambda_method : int
        LAMBDA option: 1 ILS, 2 rounding, 3 bootstrapping, 4 PAR, 5 ILS with ratio test.
    init_sigma_offset, init_sigma_vel, init_sigma_cr, init_sigma_ther : float
        A-priori standard deviations of offset (m), velocity (m/yr), cross-range position (m) and
        thermal expansion factor.
    sigma_vel_isi : float
        Predefined standard deviation of the instantaneous velocity in m/yr.
    corr_time_days : float
        Correlation length of the velocity in days.
    n_jobs : int
        Number of processes (1 = no multiprocessing).
    end_date : str or datetime or None
        None uses all images of the zarr; a date replays the processing up to that date.

    Returns
    -------
    n_new : int
        Number of epochs that were processed in this call (0 if the zarr had no new image).

    Examples
    --------
    >>> n_new = isi_processing(stm_network_pnts_path, stm_network_arcs_path, stm_init_path,
    ...                        stm_update_path, slc_path, temperature_csv, "csv", None, None, 50,
    ...                        "amplitude", "nad", "network", 3, 0.001, 0.0001, 5.0, 0.00005, 0.005,
    ...                        30, 1, None)
    """
    stm_pnts = xarray.open_zarr(stm_network_pnts_path).compute()  # network geometry
    stm_arcs = xarray.open_zarr(stm_network_arcs_path).compute()

    # Check the start date for the ISI run
    if os.path.exists(stm_update_path):
        stm_current = xarray.open_zarr(stm_update_path).compute()
    elif os.path.exists(stm_init_path):
        stm_current = xarray.open_zarr(stm_init_path).compute()
    else:
        stm_current = None
    n_done = 0 if stm_current is None else stm_current.sizes["time"]
    start_date = stm_pnts.time.values[0] if stm_current is None else stm_current.time.values[0]

    # The latest zarr (network points only)
    stm_slc = read_slc_epochs(slc_path, stm_pnts, start_date=start_date, end_date=end_date)
    n_slc = stm_slc.sizes["time"]
    if stm_current is None and n_slc < init_len:
        print(
            f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Need waiting for images to start initialization: "
            f"the zarr has {n_slc}, the initialization needs {init_len}."
        )
        return 0
    if stm_current is not None and n_slc <= n_done:
        print(
            f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} No new image: {n_done} epochs processed, "
            f"the zarr has {n_slc}."
        )
        return 0

    print(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} {n_slc - n_done} new image(s): {n_done} -> {n_slc} epochs.")
    temperature = get_temperature(
        stm_slc.time.values,
        temperature_csv,
        option=temperature_option,
        weather_file=weather_file,
        station_file=station_file,
    )

    # Initialization (first time only)
    if stm_current is None:
        print(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Initializing arcs...")
        stm_current = run_initialization(
            stm_slc,
            stm_arcs,
            temperature=temperature,
            init_len=init_len,
            key_quality=init_key_quality,
            quality_method=quality_method,
            arc_mode=arc_mode,
            sigma_offset=init_sigma_offset,
            sigma_vel=init_sigma_vel,
            sigma_cr=init_sigma_cr,
            sigma_ther=init_sigma_ther,
            method=lambda_method,
            n_jobs=n_jobs,
        )
        save_stm(stm_current, stm_init_path)
        print(
            f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Initialization STM saved: "
            f"{stm_current.sizes['space']} arcs, {stm_current.sizes['time']} epochs."
        )

    # Update with all new epochs
    stm_update = run_nrt_update(
        stm_current,
        stm_slc,
        temperature=temperature,
        key_quality=init_key_quality,
        sigma_vel_isi=sigma_vel_isi,
        corr_time_days=corr_time_days,
        n_jobs=n_jobs,
    )
    save_stm(stm_update, stm_update_path)
    print(
        f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Update STM saved: {stm_update.sizes['time']} epochs, "
        f"last image {stm_update.dates.values[-1]}."
    )
    return n_slc - n_done


if __name__ == "__main__":

    def get_free_port():
        """Get a non-occupied port number."""
        sock = socket.socket()
        sock.bind(("", 0))  # Bind a port, it will be busy now
        freesock = sock.getsockname()[1]  # get the port number
        sock.close()  # Free the port, so it can be used later
        return freesock

    N_WORKERS = JOB_DEFINITIONS["jobs"]["isi"]["bash-file"]["bash-file-slurm-cluster"]["slurm-cluster-n-workers"]
    FREE_SOCKET = get_free_port()  # Get a free port
    cluster = SLURMCluster(
        name="dask-worker",  # Name of the Slurm job
        queue="normal",  # Name of the node partition on your SLURM system
        cores=4,  # Number of cores per worker
        memory="30 GB",  # Total amount of memory per worker
        processes=1,  # Number of Python processes per worker
        walltime=JOB_DEFINITIONS["jobs"]["isi"]["bash-file"]["bash-file-slurm-cluster"]["slurm-cluster-worker-time"],
        scheduler_options={
            "dashboard_address": f":{FREE_SOCKET}",  # Host Dashboard in a free socket
        },
    )
    cluster.scheduler.no_workers_timeout = (
        24 * 60 * 60
    )  # If no workers are detected for 24 hours, terminate (#208/#435)
    ADDRESS = None
    cluster.scale(jobs=N_WORKERS)
    client = Client(cluster)

    # The arcs are only generated if they do not exist yet
    if rebuild_network or not (os.path.exists(stm_network_pnts_path) and os.path.exists(stm_network_arcs_path)):
        arc_generation(
            slc_path=slc_path,
            aoi_file=aoi_file,
            metadata_path=metadata_path,
            metadata_type=metadata_type,
            satellite=satellite,
            track=track,
            direction=direction,
            first_date=first_date,
            last_date=last_date,
            mother_epoch=mother_epoch,
            ps_selection_method=ps_selection_method,
            threshold=threshold,
            chunks_ps_selection=chunks_ps_selection,
            start_date_ps_selection=start_date_ps_selection,
            end_date_ps_selection=end_date_ps_selection,
            network_crs=network_crs,
            network_x_crds=network_x_crds,
            network_y_crds=network_y_crds,
            min_point_distance=min_point_distance,
            max_arc_length=max_arc_length,
            network_formation_method=network_formation_method,
            min_network_links=min_network_links,
            network_partition_number=network_partition_number,
            network_dphase_method=network_dphase_method,
            orbit_mode=orbit_mode,
            orbit_resolution=orbit_resolution,
            orbit_file=orbit_file,
            stm_network_pnts_path=stm_network_pnts_path,
            stm_network_arcs_path=stm_network_arcs_path,
        )
        # Arcs refer to the points of the network: results of older arcs are invalid
        for old_path in (stm_init_path, stm_update_path):
            if os.path.exists(old_path):
                shutil.rmtree(old_path)
                print(
                    f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Removed {old_path} "
                    f"(it belongs to the previously generated arcs)."
                )

    isi_processing(
        stm_network_pnts_path=stm_network_pnts_path,
        stm_network_arcs_path=stm_network_arcs_path,
        stm_init_path=stm_init_path,
        stm_update_path=stm_update_path,
        slc_path=slc_path,
        temperature_csv=temperature_csv,
        temperature_option=temperature_option,
        weather_file=weather_file,
        station_file=station_file,
        init_len=init_len,
        init_key_quality=init_key_quality,
        quality_method=quality_method,
        arc_mode=arc_mode,
        lambda_method=lambda_method,
        init_sigma_offset=init_sigma_offset,
        init_sigma_vel=init_sigma_vel,
        init_sigma_cr=init_sigma_cr,
        init_sigma_ther=init_sigma_ther,
        sigma_vel_isi=sigma_vel_isi,
        corr_time_days=corr_time_days,
        n_jobs=n_jobs,
        end_date=end_date,
    )
