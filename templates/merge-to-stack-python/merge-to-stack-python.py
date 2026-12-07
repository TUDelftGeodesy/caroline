import glob
import logging
import os
import socket

import dask.array as da
import numpy as np
from dask.distributed import Client
from dask_jobqueue import SLURMCluster
from depsi.utils import crop_slc_spacetime

import sarxarray as sxr
from caroline.config import get_config

CONFIG = get_config()
JOB_DEFINITIONS = get_config(f"{CONFIG['CAROLINE_INSTALL_DIRECTORY']}/config/job-definitions.yaml", flatten=False)

logger = logging.getLogger(__name__)

znap_output_path = "**snap-output-path**"
zarr_output_path = "**merge_to_stack_python_output_filename**.zarr"
aoi_path = "**general:shape-file:directory**/**general:shape-file:aoi-name**_shape.shp"


def get_free_port():
    """Get a non-occupied port number."""
    sock = socket.socket()
    sock.bind(("", 0))  # Bind a port, it will be busy now
    freesock = sock.getsockname()[1]  # get the port number
    sock.close()  # Free the port, so it can be used later
    return freesock


# ---- Config 2: Dask configuration ----

# Option 1: Initiate a new SLURMCluster
# Uncomment the following part to setup a new Dask SLURMCluster
N_WORKERS = JOB_DEFINITIONS["jobs"]["merge_to_stack_python"]["bash-file"]["bash-file-slurm-cluster"][
    "slurm-cluster-n-workers"
]  # Manual input: number of workers to spin-up
FREE_SOCKET = get_free_port()  # Get a free port
cluster = SLURMCluster(
    name="dask-worker",  # Name of the Slurm job
    queue="normal",  # Name of the node partition on your SLURM system
    cores=4,  # Number of cores per worker
    memory="30 GB",  # Total amount of memory per worker
    processes=1,  # Number of Python processes per worker
    walltime=JOB_DEFINITIONS["jobs"]["merge_to_stack_python"]["bash-file"]["bash-file-slurm-cluster"][
        "slurm-cluster-worker-time"
    ],  # Reserve each worker for X hour
    scheduler_options={
        "dashboard_address": f":{FREE_SOCKET}",  # Host Dashboard in a free socket
    },
)
cluster.scheduler.no_workers_timeout = 3 * 60 * 60  # If no workers are detected for 3 hours, terminate (#208)

cluster.scale(jobs=N_WORKERS)
client = Client(cluster)


znaps = glob.glob(f"{znap_output_path}/*-coreg.znap")

logger.info("Reading data...")
data = sxr.from_znap(znaps)
data = data.rename({"latitude": "lat", "longitude": "lon", "elevation": "h"})

logger.info("Cropping...")
cropped_data = crop_slc_spacetime(data, aoi_filename=aoi_path)

cropped_data = cropped_data.chunk({"azimuth": 400, "range": 800, "time": 50})

cropped_data = cropped_data.assign(
    {
        "real": (list(cropped_data["complex"].dims), da.real(cropped_data["complex"].data)),
        "imag": (list(cropped_data["complex"].dims), da.imag(cropped_data["complex"].data)),
    }
)

cropped_data = cropped_data.drop_vars(["complex", "amplitude", "phase"])
# removing the metadata to be able to write to zarr again
cropped_data.attrs = {}

# Fix the encoding to ensure legit zeroes are not overwritten
cropped_data = cropped_data.drop_encoding()
encoding = {
    name: {"_FillValue": np.nan}
    for name, var in cropped_data.variables.items()
    if np.issubdtype(var.dtype, np.floating)
}

logger.info("Writing...")
# Check if:
# 1) The target zarr file exists,
# 2) Time coordinates after appending are not unique and monotonic increasing
# If both conditions are met, write appendingly
existing_time_coords = sxr.open_zarr(zarr_output_path)["time"].values
time_coords_after_append = np.concatenate(
    [existing_time_coords, cropped_data["time"].values]
)
flag_zarr_exists = os.path.exists(zarr_output_path)
flag_time_coords_unique_monotonic = np.all(np.diff(time_coords_after_append) > 0)
logger.debug(f"Zarr storage exists: {flag_zarr_exists}")
logger.debug(
    f"Time coordinates are unique and monotonic: {flag_time_coords_unique_monotonic}"
)
if flag_zarr_exists and flag_time_coords_unique_monotonic:
    logger.info(f"Appending {cropped_data.sizes['time']} images to existing zarr file.")
    cropped_data.to_zarr(
        zarr_output_path, mode="a", append_dim="time", zarr_format=2, encoding=encoding
    )
else:
    cropped_data.to_zarr(zarr_output_path, mode="w", zarr_format=2, encoding=encoding)

logger.info("Finished! Closing client...")
try:
    client.close()
except TimeoutError:  # if this command times out we let the job finishing up take care of closing everything
    pass
