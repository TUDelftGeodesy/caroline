"""Run the original PS DePSI workflow as originally implemented in Matlab."""

import logging
import socket
from datetime import datetime

import numpy as np
import sarxarray
import xarray
from dask.distributed import Client
from dask_jobqueue import SLURMCluster
from depsi.arc_estimation import periodogram
from depsi.atmosphere_estimation import estimate_atmosphere_phase
from depsi.classification import network_stm_selection, ps_selection
from depsi.constants import SPEED_OF_LIGHT
from depsi.densification import densification
from depsi.io import (
    export_convex_hull_to_shapefile,
    export_to_csv,
    export_to_shapefile,
    export_to_skygeo_portal,
    read_slc_stack,
)
from depsi.model_estimation import MODEL_NAMES_PARAMS, estimate_model_params
from depsi.network import form_network, spatial_integration
from depsi.point_quality import compute_spatiotemporal_consistency, detect_side_lobes
from depsi.postprocessing import stm_point_filter
from depsi.transformations import radar_to_latlonh
from depsi.utils import (
    add_stm_time_deltas,
    convert_geographic_coords_to_euclidean,
    crop_slc_spacetime,
    stm_compute_single_time_differences,
)
from depsi.viewing_geometry import add_local_viewing_geometry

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

start_at_checkpoint = 0  # 0 from start, 1 post atmosphere estimation, 2 post densification, 3 for output generation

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
reference_point_index_az = "**reference_point_index_azimuth**"
reference_point_index_r = "**reference_point_index_range**"
reference_point_mode = "**reference_point_mode**"
if reference_point_index_az == "None":
    reference_point_index_az = None
else:
    reference_point_index_az = int(reference_point_index_az)
if reference_point_index_r == "None":
    reference_point_index_r = None
else:
    reference_point_index_r = int(reference_point_index_r)

if (reference_point_index_az is None) != (reference_point_index_r is None):
    raise ValueError("Both reference point coordinates must be specified.")

# PS selection method
ps_selection_method = "**depsi:depsi-settings:ps-selection:method**"
threshold = float("**depsi:depsi-settings:ps-selection:threshold**")
chunks_ps_selection = int("**depsi:depsi-settings:ps-selection:chunk-size**")
ps_selection_mode = "**depsi:depsi-settings:ps-selection:mode**"
if ps_selection_mode == "initialization":
    start_date_ps_selection = "**depsi:depsi-settings:ps-selection:init-settings:start-date**"
    end_date_ps_selection = int("**depsi:depsi-settings:ps-selection:init-settings:init-length**")
else:
    start_date_ps_selection = None
    end_date_ps_selection = None

# Sidelobes
do_sidelobe_detection = True if "**depsi:depsi-settings:sidelobe-detection:do-sidelobe-detection**" == "True" else False
max_pixel_dist = int("**depsi:depsi-settings:sidelobe-detection:maximum-pixel-distance**")
min_correlation = float("**depsi:depsi-settings:sidelobe-detection:minimum-correlation**")

# Network formation
network_crs = "**depsi:depsi-settings:network-formation:coordinate-reference-system:type**"
network_x_crds = "**depsi:depsi-settings:network-formation:coordinate-reference-system:x-label**"
network_y_crds = "**depsi:depsi-settings:network-formation:coordinate-reference-system:y-label**"
min_point_distance = int("**depsi:depsi-settings:network-formation:arc-settings:minimum-length**")  # meters
max_arc_length = float("**depsi:depsi-settings:network-formation:arc-settings:maximum-length**")  # degrees (lat/lon)
network_formation_method = "**depsi:depsi-settings:network-formation:network-settings:method**"
min_network_links = int("**depsi:depsi-settings:network-formation:network-settings:minimum-links**")
network_partition_number = int("**depsi:depsi-settings:network-formation:network-settings:partition-number**")
network_dphase_method = "**depsi:depsi-settings:network-formation:network-settings:dphase-method**"
min_periodogram_iterations = int("**depsi:depsi-settings:network-formation:periodogram-settings:minimum-iterations**")
arc_quality_threshold = float("**depsi:depsi-settings:network-formation:arc-settings:quality-threshold**")
model_types = "**depsi:depsi-settings:general:models**".strip("[] ").split(",")
model_types = [m.strip(""""' """) for m in model_types]

# atmosphere
euclidean_epsg_code_number = int("**depsi:depsi-settings:general:euclidean-reference-frame-epsg-number**")
atmo_unmodeled_displacement_filter_length = int(
    "**depsi:depsi-settings:atmosphere:unmodeled-displacement:filter-length**"
)
atmo_unmodeled_displacement_sampling_rate = int(
    "**depsi:depsi-settings:atmosphere:unmodeled-displacement:sampling-rate**"
)
atmo_unmodeled_displacement_filter_type = "**depsi:depsi-settings:atmosphere:unmodeled-displacement:filter-type**"

atmo_kriging_n_nearest_neighbours = "**depsi:depsi-settings:atmosphere:kriging:n-nearest-neighbours**"
if atmo_kriging_n_nearest_neighbours == "None":
    atmo_kriging_n_nearest_neighbours = None
else:
    atmo_kriging_n_nearest_neighbours = int(atmo_kriging_n_nearest_neighbours)
atmo_kriging_backend = "**depsi:depsi-settings:atmosphere:kriging:backend**"

atmo_empirical_variogram_method = "**depsi:depsi-settings:atmosphere:empirical-variogram:method**"
atmo_empirical_variogram_nlags = int("**depsi:depsi-settings:atmosphere:empirical-variogram:number-of-lags**")
atmo_empirical_variogram_cutoff_distance = float(
    "**depsi:depsi-settings:atmosphere:empirical-variogram:cutoff-distance**"
)

atmo_variogram_model = "**depsi:depsi-settings:atmosphere:variogram:model**"
atmo_variogram_drift_terms = "**depsi:depsi-settings:atmosphere:variogram:drift-terms**"

# Densification
n_densification_connections = int("**depsi:depsi-settings:densification:number-of-connections**")

# Spatio-temporal consistency
stc_min_dist = int("**depsi:depsi-settings:spatiotemporal-consistency:minimum-distance**")  # meters
stc_max_dist = int("**depsi:depsi-settings:spatiotemporal-consistency:maximum-distance**")  # meters

# Viewing geometry
orbit_mode = "**depsi:depsi-settings:viewing-geometry:orbit:mode**"
orbit_resolution = float("**depsi:depsi-settings:viewing-geometry:orbit:resolution**")
orbit_file = "**caroline_plugins_directory**/DePSI/**depsi:depsi-settings:viewing-geometry:orbit:filename**"

# output settings
filter_dict = eval("**constructed_filtering_dictionary**")
output_types = []
if "**depsi:depsi-settings:output:csv:produce-csv**" == "1":
    output_types.append("csv")

if "**depsi:depsi-settings:output:csv-web-portal:produce-csv-web-portal**" == "1":
    output_types.append("csv_web_portal")

if "**depsi:depsi-settings:output:shapefile:produce-shapefile**" == "1":
    output_types.append("shapefile")

if "**depsi:depsi-settings:output:convex-hull:produce-convex-hull**" == "1":
    output_types.append("convex_hull")

# csv export
csv_save_path = f"**output_path**/**depsi:general:AoI-name**_{satellite.lower()}_{direction}_t{track:0>3d}.csv"
csv_ts_proj = "**depsi:depsi-settings:output:csv:timeseries-projection**"
csv_point_annotation_label = f"**depsi:general:AoI-name**_{satellite}_{direction}_t{track:0>3d}"

# csv web portal export
csv_web_save_path = (
    f"**output_path**/**depsi:general:AoI-name**_{satellite.lower()}_{direction}_{track:0>3d}_portal.csv"
)
csv_web_ts_proj = "**depsi:depsi-settings:output:csv-web-portal:timeseries-projection**"
csv_web_point_annotation_label = f"**depsi:general:AoI-name**_{satellite}_{direction}_t{track:0>3d}"

# shapefile export
shape_save_path = f"**output_path**/**depsi:general:AoI-name**_{satellite.lower()}_{direction}_{track:0>3d}.shp"
shape_projection = "**depsi:depsi-settings:output:shapefile:projection**"  # RD or WGS84
shape_point_annotation_label = f"**depsi:general:AoI-name**_{satellite}_{direction}_t{track:0>3d}"

# convex hull export
chull_save_path = f"**output_path**/**depsi:general:AoI-name**_{satellite.lower()}_{direction}_{track:0>3d}_chull.shp"
chull_projection = "**depsi:depsi-settings:output:convex-hull:projection**"  # RD or WGS84

# zarr export & checkpoints (NEEDS {}!)
stm_save_path = f"**output_path**/**depsi:general:AoI-name**_{satellite.lower()}_{direction}_{track:0>3d}" + "_{}.zarr"

logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Reading Metadata...")
metadata = sarxarray.read_metadata(metadata_path, driver=metadata_type)

if not isinstance(metadata["wavelength"], float):
    if isinstance(metadata["radar_frequency"], float):
        metadata["wavelength"] = SPEED_OF_LIGHT / metadata["radar_frequency"]
    else:
        raise ValueError("wavelength is missing from metadata and cannot be reconstructed from frequency!")


def get_reference_point_index(stm, azimuth, rnge):
    """Get the positional index of a reference point from its radar coordinates."""
    if azimuth is None and rnge is None:
        return None
    if azimuth is None or rnge is None:
        raise ValueError("Both reference point coordinates must be specified.")

    indices = np.flatnonzero((stm.azimuth.values == azimuth) & (stm.range.values == rnge))
    if len(indices) != 1:
        raise ValueError(f"Expected exactly one reference point [{azimuth}, {rnge}], " f"but found {len(indices)}.")
    return int(indices[0])


def get_reference_point_coordinates(stm):
    """Get the radar coordinates of the reference point of an STM."""
    idx = int(stm.attrs["idx_refpnt"])
    if not 0 <= idx < stm.sizes["space"]:
        raise ValueError(f"Invalid reference point index: {idx}")
    return (
        stm.azimuth.isel(space=idx).values.item(),
        stm.range.isel(space=idx).values.item(),
    )


def store_reference_point(stm, azimuth, rnge):
    """Store the reference point identity and its index in this STM."""
    stm.attrs["idx_refpnt"] = get_reference_point_index(stm, azimuth, rnge)
    stm.attrs["reference_point_azimuth"] = azimuth
    stm.attrs["reference_point_range"] = rnge


def restore_reference_point(stm):
    """Restore the reference point identity from a corrected checkpoint."""
    if not all(key in stm.attrs for key in ("reference_point_azimuth", "reference_point_range")):
        raise ValueError("Checkpoint lacks reference point coordinates; restart from checkpoint 0.")
    azimuth = stm.attrs["reference_point_azimuth"]
    rnge = stm.attrs["reference_point_range"]
    store_reference_point(stm, azimuth, rnge)
    return azimuth, rnge


def get_free_port():
    """Get a non-occupied port number."""
    sock = socket.socket()
    sock.bind(("", 0))  # Bind a port, it will be busy now
    freesock = sock.getsockname()[1]  # get the port number
    sock.close()  # Free the port, so it can be used later
    return freesock


N_WORKERS = JOB_DEFINITIONS["jobs"]["depsi"]["bash-file"]["bash-file-slurm-cluster"]["slurm-cluster-n-workers"]
FREE_SOCKET = get_free_port()  # Get a free port
cluster = SLURMCluster(
    name="dask-worker",  # Name of the Slurm job
    queue="normal",  # Name of the node partition on your SLURM system
    cores=4,  # Number of cores per worker
    memory="30 GB",  # Total amount of memory per worker
    processes=1,  # Number of Python processes per worker
    walltime=JOB_DEFINITIONS["jobs"]["depsi"]["bash-file"]["bash-file-slurm-cluster"]["slurm-cluster-worker-time"],
    scheduler_options={
        "dashboard_address": f":{FREE_SOCKET}",  # Host Dashboard in a free socket
    },
)
cluster.scheduler.no_workers_timeout = 24 * 60 * 60  # If no workers are detected for 24 hours, terminate (#208/#435)
ADDRESS = None
cluster.scale(jobs=N_WORKERS)
client = Client(cluster)

if start_at_checkpoint < 1:
    # 1. Project setup
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Reading SLC stack...")
    slcs = read_slc_stack(slc_path)
    slcs = slcs.drop_encoding()

    # 2. Scatterer selection
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Start cropping...")
    cropped_slcs = crop_slc_spacetime(slcs, aoi_filename=aoi_file, start_date=first_date, end_date=last_date)

    if reference_point_mode == "relative" and reference_point_index_r is not None:
        az0 = cropped_slcs.azimuth.values[0]
        r0 = cropped_slcs.range.values[0]
        reference_point_index_az = reference_point_index_az + az0 - 1
        reference_point_index_r = reference_point_index_r + r0 - 1  # minus 1 to account for Matlab/Python indexing

    # ######## POINT SELECTION WITH THE PARAMETERS ABOVE ############
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Starting PS selection...")
    stm = ps_selection(
        cropped_slcs,
        method=ps_selection_method,
        threshold=threshold,
        ps_selection_start_date=start_date_ps_selection,
        ps_selection_end_date=end_date_ps_selection,
        output_chunks=chunks_ps_selection,
        mem_persist=False,
    )
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Selected {len(stm.space)} PS.")

    reference_point_index = get_reference_point_index(stm, reference_point_index_az, reference_point_index_r)

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Computing single differences and temporal baseline...")
    stm = stm_compute_single_time_differences(stm, single_difference_mother=mother_epoch)
    stm = add_stm_time_deltas(stm)
    stm = stm.assign(
        {
            "temporal_baseline": (
                ["time"],
                stm.years_since_first_img.values - stm.years_since_first_img.sel(time=stm.ps_sd_mother).values,
            )
        }
    )

    # sidelobe removal
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Removing sidelobes...")
    if do_sidelobe_detection:
        side_lobes_array, _ = detect_side_lobes(
            stm, max_pixel_dist, min_correlation, "sd_complex", "sd_amplitude_unnormalized"
        )

        mask_sidelobes = np.ones(len(stm.space), dtype=bool)
        mask_sidelobes[side_lobes_array] = False

    else:
        logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Skipping sidelobe detection...")
        mask_sidelobes = np.ones(len(stm.space), dtype=bool)

    stm = stm.isel(space=mask_sidelobes)
    stm = stm.chunk({"space": chunks_ps_selection})
    reference_point_index = get_reference_point_index(stm, reference_point_index_az, reference_point_index_r)

    logger.info(
        f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Removed {np.sum(~mask_sidelobes)} sidelobes from the STM, "
        f"{len(stm.space)} remain."
    )

    # 6a. Geocoding
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Starting geocoding...")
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

    # Add Euclidean coords in preparation for atmosphere estimation
    # (here so it is also present in the first order network)
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Adding Euclidean coordinates...")
    crd_x, crd_y = convert_geographic_coords_to_euclidean(
        stm["lon"].values, stm["lat"].values, target_crs=f"EPSG:{euclidean_epsg_code_number}"
    )
    stm = stm.assign_coords(
        {
            f"x_euclidean_proj_epsg{euclidean_epsg_code_number}": (["space"], crd_x),
            f"y_euclidean_proj_epsg{euclidean_epsg_code_number}": (["space"], crd_y),
        }
    )

    # 3a. Network construction
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Removing mother from network STM...")
    mother_epoch_index = np.where(stm.time.values == stm.sel(time=stm.ps_sd_mother).time.values)[0][0]
    non_mother = [True] * len(stm.time.values)
    non_mother[mother_epoch_index] = False
    stm_without_mother_epoch = stm.isel(time=non_mother)
    stm_without_mother_epoch = stm_without_mother_epoch.chunk({"time": -1})

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Selecting first-order network points...")
    stm_network_pnts = network_stm_selection(
        stm=stm_without_mother_epoch,
        min_dist=min_point_distance,
        crs=network_crs,
        azimuth_spacing=metadata["azimuth_pixel_spacing"],
        range_spacing=metadata["range_pixel_spacing"],
        sortby_var="time_selection_" + ps_selection_method,
        x_var=network_x_crds,
        y_var=network_y_crds,
        include_index=[reference_point_index] if reference_point_index is not None else None,
    )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Forming first-order network...")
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
        f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Formed first-order network with {len(stm_network_pnts.space)} "
        f"points and {len(stm_network_arcs.space)} arcs."
    )

    reference_point_index_fon = get_reference_point_index(
        stm_network_pnts, reference_point_index_az, reference_point_index_r
    )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Estimating ambiguities through periodogram...")
    _, ambiguities, _, _, ens_coh = periodogram(
        stm_network_arcs,
        key_dphase="d_phase",
        key_h2ph="h2ph",
        key_Btemporal="Btemp",
        min_steps=min_periodogram_iterations,
    )
    stm_network_arcs["ambiguities"] = ambiguities
    stm_network_arcs["temp_coh"] = ens_coh

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Computing periodogram output...")
    stm_network_pnts = stm_network_pnts.compute()
    stm_network_arcs = stm_network_arcs.compute()

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Integrating the spatial network...")
    _, stm_pnts_output = spatial_integration(
        stm_network_pnts,
        stm_network_arcs,
        key_arc_quality="temp_coh",
        threshold_arc_quality=arc_quality_threshold,
        idx_refpnt=reference_point_index_fon,
    )

    reference_point_index_az, reference_point_index_r = get_reference_point_coordinates(stm_pnts_output)

    # 4. Atmosphere estimation
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Estimating the mother atmosphere...")
    stm_pnts_output = stm_pnts_output.chunk({"time": -1, "space": 1000})
    stm_pnts_output, _ = estimate_model_params(
        stm=stm_pnts_output,
        models=model_types,
        key_observations="unwrapped_phase",
        key_h2ph="sd_h2ph",
        key_time="temporal_baseline",
    )

    stm_pnts_output = stm_pnts_output.rename_vars(
        {
            "pnt_offset": "mother_atmosphere",
        }
    )
    # Rename the space dimension since it will otherwise clash with the space dimension of the predicted coordinates
    stm_pnts_output = stm_pnts_output.rename_dims({"space": "space_fon"})

    logger.info(
        f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Creating the atmosphere prediction coordinate dataset..."
    )
    atmosphere_prediction_coords = xarray.Dataset(
        coords={
            f"x_euclidean_proj_epsg{euclidean_epsg_code_number}": (
                "space",
                stm[f"x_euclidean_proj_epsg{euclidean_epsg_code_number}"].values,
            ),
            f"y_euclidean_proj_epsg{euclidean_epsg_code_number}": (
                "space",
                stm[f"y_euclidean_proj_epsg{euclidean_epsg_code_number}"].values,
            ),
        }
    )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Estimating the atmospheric phase screens...")
    # import pdb; pdb.set_trace()
    atmospheric_phase_screens = estimate_atmosphere_phase(
        stm=stm_pnts_output,
        prediction_coords=atmosphere_prediction_coords,
        psc_phase_residuals="phase_residuals",
        atmosphere_mother="mother_atmosphere",
        key_Btemporal="temporal_baseline",
        unmodeled_displacement_args={
            "filter_length": atmo_unmodeled_displacement_filter_length,
            "sampling_rate": atmo_unmodeled_displacement_sampling_rate,
            "filter_type": atmo_unmodeled_displacement_filter_type,
        },
        kriging_args={
            "n_nearest_neighbors": atmo_kriging_n_nearest_neighbours,
            "kriging_backend": atmo_kriging_backend,
            "empirical_variogram_args": {
                "method": atmo_empirical_variogram_method,
                "nlags": atmo_empirical_variogram_nlags,
                "cutoff": atmo_empirical_variogram_cutoff_distance,
            },
            "variogram_args": {
                "variogram_model": atmo_variogram_model,
                "variogram_parameters": None,  # to be estimated from the empirical variogram
                "drift_terms": atmo_variogram_drift_terms,
            },
        },
        stm_coords_metadata={
            "mode": "euclidean",
            "x_label": f"x_euclidean_proj_epsg{euclidean_epsg_code_number}",
            "y_label": f"y_euclidean_proj_epsg{euclidean_epsg_code_number}",
            "space_dim_name": "space_fon",
        },
        prediction_coords_metadata={
            "mode": "euclidean",
            "x_label": f"x_euclidean_proj_epsg{euclidean_epsg_code_number}",
            "y_label": f"y_euclidean_proj_epsg{euclidean_epsg_code_number}",
            "space_dim_name": "space",
        },
    )

    # create the zero layer for the mother atmosphere to be appended to the interferometric atmospheric phase screens
    mother_atmo_stm = xarray.Dataset(
        data_vars={
            "atmosphere_predicted": ("space", np.zeros((len(stm.space),))),
            "atmosphere_sigmasq": ("space", np.zeros((len(stm.space),))),
        },
        coords=stm["phase"].sel(time=stm.ps_sd_mother).coords,
    )

    atmosphere = xarray.concat([atmospheric_phase_screens, mother_atmo_stm], dim="time").sortby("time")

    # Add the atmosphere into the original STM
    stm["atmosphere_predicted"] = atmosphere["atmosphere_predicted"].transpose("space", "time")
    stm["atmosphere_sigmasq"] = atmosphere["atmosphere_sigmasq"].transpose("space", "time")
    store_reference_point(stm, reference_point_index_az, reference_point_index_r)

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Removing the atmospheric phase screens...")
    stm["sd_phase_minus_atmo"] = (stm["sd_phase"] - stm["atmosphere_predicted"] + np.pi) % (2 * np.pi) - np.pi

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Checkpoint 1: saving to zarr...")
    stm = stm.chunk({"time": -1, "space": 1000})
    stm = stm.drop_encoding()
    stm.to_zarr(stm_save_path.format("4atmo"), mode="w", zarr_format=2)
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Checkpoint 1: Saved! Reloading...")

if start_at_checkpoint < 2:
    stm = xarray.open_zarr(stm_save_path.format("4atmo"))
    reference_point_index_az, reference_point_index_r = restore_reference_point(stm)
    reference_point_index = stm.attrs["idx_refpnt"]
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Checkpoint 1: Re-loaded!")

    # 3b. Network construction
    mother_epoch_index = np.where(stm.time.values == stm.sel(time=stm.ps_sd_mother).time.values)[0][0]
    non_mother = [True] * len(stm.time.values)
    non_mother[mother_epoch_index] = False
    stm_atmo_corr_without_mother_epoch = stm.isel(time=non_mother)
    stm_atmo_corr_without_mother_epoch = stm_atmo_corr_without_mother_epoch.chunk({"time": -1})

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Selecting first-order network points...")
    stm_network_pnts = network_stm_selection(
        stm=stm_atmo_corr_without_mother_epoch,
        min_dist=min_point_distance,
        crs=network_crs,
        azimuth_spacing=metadata["azimuth_pixel_spacing"],
        range_spacing=metadata["range_pixel_spacing"],
        sortby_var="time_selection_" + ps_selection_method,
        x_var=network_x_crds,
        y_var=network_y_crds,
        include_index=[reference_point_index],
    )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Forming first-order network...")
    stm_network_arcs = form_network(
        stm_network_pnts,
        key_phase="sd_phase_minus_atmo",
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
        f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Formed first-order network with {len(stm_network_pnts.space)} "
        f"points and {len(stm_network_arcs.space)} arcs."
    )

    reference_point_index_fon = get_reference_point_index(
        stm_network_pnts, reference_point_index_az, reference_point_index_r
    )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Estimating ambiguities through periodogram...")
    _, ambiguities, _, _, ens_coh = periodogram(
        stm_network_arcs,
        key_dphase="d_phase",
        key_h2ph="h2ph",
        key_Btemporal="Btemp",
        min_steps=min_periodogram_iterations,
    )
    stm_network_arcs["ambiguities"] = ambiguities
    stm_network_arcs["temp_coh"] = ens_coh

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Computing periodogram output...")

    stm_network_pnts = stm_network_pnts.compute()
    stm_network_arcs = stm_network_arcs.compute()

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Integrating the spatial network...")
    _, stm_firstordernetwork = spatial_integration(
        stm_network_pnts,
        stm_network_arcs,
        key_sdphase="sd_phase_minus_atmo",
        key_arc_quality="temp_coh",
        threshold_arc_quality=arc_quality_threshold,
        idx_refpnt=reference_point_index_fon,
    )

    reference_point_index_fon = int(stm_firstordernetwork.attrs["idx_refpnt"])
    reference_point_index_az, reference_point_index_r = get_reference_point_coordinates(stm_firstordernetwork)

    # 5. Densification
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Starting densification...")
    stm_firstordernetwork = stm_firstordernetwork.chunk({"space": 5000, "time": 50})
    stm_atmo_corr_without_mother_epoch = stm_atmo_corr_without_mother_epoch.chunk({"space": 5000, "time": 50})
    stm_densified = densification(
        stm_atmo_corr_without_mother_epoch,
        stm_firstordernetwork,
        idx_refpnt=reference_point_index_fon,
        n_connections=n_densification_connections,
        key_sdphase="sd_phase_minus_atmo",
        key_h2ph="sd_h2ph",
        key_Btemporal="temporal_baseline",
    )
    store_reference_point(stm_densified, reference_point_index_az, reference_point_index_r)

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Estimating the model parameters...")
    stm_densified = stm_densified.chunk({"space": 1000, "time": -1})
    stm_densified, model_parameter_layer_names = estimate_model_params(
        stm=stm_densified,
        models=model_types,
        key_observations="unwrapped_phase",
        key_h2ph="sd_h2ph",
        key_time="temporal_baseline",
    )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Checkpoint 2: saving to zarr...")
    stm_densified = stm_densified.chunk({"time": -1, "space": 1000})
    stm_densified = stm_densified.drop_encoding()
    stm_densified.to_zarr(stm_save_path.format("5dens"), mode="w", zarr_format=2)
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Checkpoint 2: Saved! Reloading...")

if start_at_checkpoint < 3:
    stm_densified = xarray.open_zarr(stm_save_path.format("5dens"))
    reference_point_index_az, reference_point_index_r = restore_reference_point(stm_densified)
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Checkpoint 2: Re-loaded!")

    # re-get model parameter layer names if necessary
    if start_at_checkpoint > 1:
        models = []
        for model_name in MODEL_NAMES_PARAMS.keys():
            if model_name in model_types:
                models.append(model_name)
        model_parameter_layer_names = []
        for model in models:
            model_parameter_layer_names.extend(MODEL_NAMES_PARAMS[model])

    # 6b. Geocoding
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Starting geocoding...")
    latlonh = radar_to_latlonh(
        azimuth_coords=stm_densified.azimuth.values,
        range_coords=stm_densified.range.values,
        elevation=stm_densified.pnt_height.values,
        metadata=metadata,
    )

    stm_densified["lat"].data = latlonh[0].flatten()
    stm_densified["lon"].data = latlonh[1].flatten()
    stm_densified["h"].data = latlonh[2].flatten()

    # 7. STC Calculation
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Calculating the unwrapped phase timeseries...")
    stm_densified["unwrapped_phase"].data = stm_densified["unwrapped_phase"].values

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Calculating spatiotemporal consistency...")
    stm_densified = compute_spatiotemporal_consistency(
        stm_densified,
        min_dist=stc_min_dist,
        max_dist=stc_max_dist,
        x_crd_layer_name="lon",
        y_crd_layer_name="lat",
        coordinate_type="geographic",
    )

    # 8. Scatterer filtering
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Filtering scatterers...")
    for layer in filter_dict.keys():
        stm_densified = stm_point_filter(
            stm=stm_densified,
            layer_to_filter=layer,
            vmin=filter_dict[layer][0],
            vmax=filter_dict[layer][1],
            return_removed=False,
        )
    stm_densified = stm_densified.chunk({"time": -1, "space": 1000})

    store_reference_point(stm_densified, reference_point_index_az, reference_point_index_r)

    # 9. Output generation
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Adding viewing geometry...")
    stm_densified = add_local_viewing_geometry(
        stm=stm_densified,
        orbit_config_file=orbit_file,
        orbit_res=orbit_resolution,
        orbit_mode=orbit_mode,
        orbit=f"{satellite}_{direction}_t{track:0>3d}",
    )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Projecting phases and models onto the vertical...")
    stm_densified["unwrapped_phase_pov"] = stm_densified["unwrapped_phase"] / np.cos(
        np.radians(stm_densified["local_incidence_angle"])
    )
    for param in model_parameter_layer_names:
        stm_densified[param].data = stm_densified[param].values
        stm_densified[f"{param}_pov"] = stm_densified[param] / np.cos(
            np.radians(stm_densified["local_incidence_angle"])
        )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Checkpoint 3. Exporting to zarr...")
    stm_densified = stm_densified.chunk({"time": -1, "space": 1000})
    stm_densified = stm_densified.drop_encoding()
    stm_densified.to_zarr(stm_save_path.format("result"), mode="w", zarr_format=2)
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Checkpoint 3: Saved! Reloading...")

if start_at_checkpoint < 4:
    stm_densified = xarray.open_zarr(stm_save_path.format("result"))
    reference_point_index_az, reference_point_index_r = restore_reference_point(stm_densified)
    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Checkpoint 3: Re-loaded!")

    # re-get model parameter layer names if necessary
    if start_at_checkpoint > 1:
        models = []
        for model_name in MODEL_NAMES_PARAMS.keys():
            if model_name in model_types:
                models.append(model_name)
        model_parameter_layer_names = []
        for model in models:
            model_parameter_layer_names.extend(MODEL_NAMES_PARAMS[model])

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Starting export...")
    if "csv" in output_types:
        logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Exporting to CSV...")
        export_to_csv(
            stm=stm_densified,
            save_path=csv_save_path,
            model_parameter_layer_names=model_parameter_layer_names,
            ts_proj=csv_ts_proj,
            point_annotation_label=csv_point_annotation_label,
        )

    if "csv_web_portal" in output_types:
        logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Exporting to Portal CSV...")
        export_to_skygeo_portal(
            stm=stm_densified,
            save_path=csv_web_save_path,
            ts_proj=csv_web_ts_proj,
            point_annotation_label=csv_web_point_annotation_label,
            satellite=satellite,
            asc_dsc=direction,
            azimuth_spacing=metadata["azimuth_pixel_spacing"],
            range_spacing=metadata["range_pixel_spacing"],
            model_names=model_types,
            model_parameter_layer_names=model_parameter_layer_names,
        )

    if "shapefile" in output_types:
        logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Exporting to shapefile...")
        export_to_shapefile(
            stm=stm_densified,
            save_path=shape_save_path,
            projection=shape_projection,
            model_parameter_layer_names=model_parameter_layer_names,
            point_annotation_label=shape_point_annotation_label,
        )

    if "convex_hull" in output_types:
        logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Exporting to convex hull...")
        export_convex_hull_to_shapefile(
            stm=stm_densified,
            save_path=chull_save_path,
            projection=chull_projection,
        )

    logger.info(f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} Finished!")

try:
    client.close()
except TimeoutError:  # if this command times out we let the job finishing up take care of closing everything
    pass
