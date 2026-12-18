# CAROLINE Glossary

This file details the definitions of terms used in the [CAROLINE architecture](#caroline-architecture), [High-Performance Cluster usage](#hpc-functionality), and [the details of what each job does](#jobs).  

## CAROLINE Architecture
- <b>module</b>: a block in the CAROLINE [architecture](architecture.md). An example is the <i>autonomous stack building</i> module. A module has one or more submodules.
- <b>submodule</b>: a component of a module. An example is the <i>stack generation</i> submodule, part of the <i>autonomous stack building</i> module. A submodule has one or more jobs.
- <b>job</b>: a single program that achieves a clearly specified goal, that is individually submitted to the SLURM manager. The <i>stack generation</i> submodule contains 10 jobs: <i>Doris v5</i>, <i>Doris v5 cleanup</i>, <i>Doris v4</i>, <i>SNAP preparation</i>, <i>SNAP</i>, <i>SNAP fix permissions</i>, <i>reduce SLC matlab</i>, <i>reduce SLC python</i>, <i>merge to stack matlab</i>, and <i>merge to stcack python</i>. A job consists of exactly one function call to a preparation function, and optionally one bash script to be executed.
- <b>job array</b>: a group of jobs running the same single program that achieves a clearly specified goal, where each individual subjob within the job array uses different parameter settings. The <i>SNAP</i> job is submitted as a job array. See the [SLURM documentation](https://slurm.schedmd.com/job_array.html) for more details on how this works.
- <b>subjob</b>: one of the jobs running in a job array. They differentiate themselves from a job since they also have a task ID (e.g. 12345_1 instead of just 12345)
- <b>function</b>: a Python function.
- <b>plugin</b>: an external software package that is called by CAROLINE to execute a job. An example is the <i>Doris v5.0.4</i> plugin, used in the job <i>Doris v5</i> in the coregistration submodule.
- <b>patch</b>: an amendment to a plugin, where the original plugin code does not function as intended for CAROLINE. All patches are located in the `patches` directory, using the exact same folder structure as will be generated in the directory read from the `CAROLINE_PLUGINS_DIRECTORY` setting.
- <b>workflow</b>: the string of consecutive jobs required to reach a specific outcome. E.g., for a psi_batch portal layer starting from a Doris v5-reduced SLC stack, the workflow is `reduce_slc_matlab` > `DePSI` > `mrm` > `DePSI_post` > `portal upload`

- <b>status file</b>: a file detailing the status, progress, and errors of a job, produced by the job itself (so not the command line output). 

## HPC Functionality
- <b>Compute node</b>: a processor specifically intended for larger computations, on which all CAROLINE jobs are run
- <b>cronjob</b>: a job being started at specified intervals. Cronjobs will always run on login nodes
- <b>crontab</b>: the file specifying the cronjobs
- <b>HPC</b>: High-Performance Cluster, colloquially known as a supercomputer
- <b>Login node</b>: a processor on which users can interact with the file systems of an HPC, and on which cronjobs will run
- <b>SLURM manager</b>: the compute load manager that assigns jobs to compute nodes
- <b>squeue</b>: the list of jobs that have been submitted to the SLURM manager, and are currently running or waiting to run

- <b>job ID</b>: the number a job is assigned when it is submitted to the squeue. The output of the job will be in `slurm-<job ID>.out`

## Jobs
All jobs run on a single AoI on a single track. The following specifications will assume this.

- <b>s1_download</b>: this job checks if all original SLCs acquired between the specified start date and end date that are available on ASF have been downloaded to the HPC. This is achieved by querying the ASF servers and downloading any missing original SLCs.
    * input:
      * AoI in `.shp` format
    * output:
      * Original SLCs
- <b>doris_v5</b>: this job uses Doris v5 to perform the basic interferometric Sentinel-1 procedure per image pair. This includes orbit corrections, coregistration, resampling, burst merging, interferogram generation, reference phase and DEM (including reference ellipsoid) subtraction, geocoding, and coherence estimation.
    * input:
      * Original SLCs
      * AoI in `.shp` format
      * Digital Elevation Model covering the entirety of the original SLCs in `.raw` format
    * output:
      * Selection of bursts intersecting with the provided AoI (+ a small buffer)
      * Burstwise complex interferograms with reference DEM subtracted (`cint_srd.raw`)
      * Burstwise height-to-phase screens with the reference DEM subtracted (`h2ph_srd.raw`)
      * Burstwise logs of operations performed (`master.res` for the mother, `slave.res` for the daughters)
      * Burstwise geocoded pixel coordinates (`lam.raw` and `phi.raw`)
      * Burstwise resampled reramped SLC of the mother image with the reference DEM subtracted (`slave_rsmp_reramped.raw`)
      * Burstwise radarcoded DEM (`dem_radar.raw`)
      * All above products, but merged into one rectangular file instead of per burst
- <b>doris_v5_cleanup</b>: this job removes excess files produced by `doris_v5`
    * input:
      * A directory in which `doris_v5` has run
    * output:
      * The removal of intermediate files not necessary for any subsequent step
- <b>doris_v4</b>: this job performs the basic interferometric  procedure per image pair for the sensors `"ERS", "ENV", "TSX", "TDX", "PAZ", "RSAT2", "Cosmo"`, and `"ALOS2"`. This includes cropping, orbit corrections, coregistration, resampling, interferogram generation, reference phase and DEM (including reference ellipsoid) subtraction, coherence estimation, and geocoding.
    * input:
      * Original SLCs
      * AoI in `.shp` format
      * Digital Elevation Model covering the entirety of the original SLCs in `.raw` format
    * output:
      * Complex interferograms with reference DEM subtracted cropped to the AoI (`cint_srd.raw`)
      * Height-to-phase screens with the reference DEM subtracted cropped to the AoI (`h2ph_srd.raw`)
      * Logs of operations performed (`slave.res`)
      * Geocoded pixel coordinates cropped to the AoI (`lam.raw` and `phi.raw`)
      * Resampled SLC of the mother image with the reference DEM subtracted cropped to the AoI (`slave_rsmp.raw`)
      * Radarcoded DEM (`dem_radar.raw`)
- <b>snap_preparation</b>: this job prepares the necessary files and directories for the basic Sentinel-1 interferometric procedure in <b>snap_run</b>. It will not run SNAP.
    * input:
      * Original SLCs
      * AoI in .shp format
      * (Optionally) previous output from `snap_run`, used to filter which jobs should run and which can be skipped
    * output:
      * XML graphs to be processed by SNAP called `PROCESSID-<subjob-ID>-<motherEpoch>-<daughterEpoch>-graph.xml`, one for each mother/daughter combination to be processed (they will be processed by individual subjobs in `snap_run`, hence the subjob ID identifier).
      * A datestamped archive folder containing all previously present XML graphs in the processing folder
- <b>snap</b>: this job uses SNAP to perform the basic interferometric Sentinel-1 procedure per image pair as a job array (one subjob per mother/daughter combination). This includes orbit corrections, coregistration, resampling, burst merging, interferogram generation, reference phase and DEM (including reference ellipsoid) subtraction, geocoding, and coherence estimation.
    * input:
      * XML graphs, one for each subjob 
    * output:
      * A `.znap` (SNAP-specific `.zarr`)-archive, one per acquisition, containing the following layers:
        * `h2ph_<polarisation>_<epoch>`: height-to-phase screen with the reference DEM subtracted cropped to the AoI
        * `i_<polarisation>_<epoch>`: real component of the reduced SLCs cropped to the AoI
        * `q_<polarisation>_<epoch>`: imaginary component of the reduced SLCs cropped to the AoI
        * `incident_angle`: incidence angle at each pixel
        * `slant_range_time`: slant range time at each pixel
        * `elevation`: DEM (only at the mother epoch)
      - coordinates:
        * `latitude`: latitude coordinates cropped to the AoI
        * `latitude_<polarisation>`: latitude coordinates cropped to the AoI (only at the mother epoch, difference unclear)
        * `longitude`: longitude coordinates cropped to the AoI
        * `longitude_<polarisation>`: longitude coordinates cropped to the AoI (only at the mother epoch, difference unclear)
      - metadata:
        * product metadata
        * ground control points (empty)
        * pins (empty)
- <b>snap_cleanup</b>: this job sets the correct permissions on the `.znap` archives.
    * input:
      * The `.znap` archives outputted by `snap`
    * output:
      * `.znap`-archives, one per acquisition, with permissions `775`
- <b>reduce_slc_matlab</b>: this job does two things. First, it crops the output complex interferograms (that are already resampled and reference DEM-subtracted), height-to-phase screens, geocoded coordinates and mother SLC of `doris_v4` or `doris_v5` to a provided AoI. The crop is taken to be the smallest rectangle in line/pixel coordinates that completely encloses the AoI. Second, it creates the _reduced_ (i.e., resampled and reference DEM-subtracted) SLCs from the cropped complex interferograms and the mother SLC.
  * input:
    * Complex interferograms, resampled and with reference DEM subtracted (`cint_srd.raw`)
    * Height-to-phase screens with the reference DEM subtracted (`h2ph_srd.raw`)
    * Logs of operations performed (`master.res`/`slave.res`)
    * Geocoded pixel coordinates (`lam.raw` and `phi.raw`)
    * Resampled (S-1 reramped) SLC of the mother image with the reference DEM subtracted (`slave_rsmp.raw` or `slave_rsmp_reramped.raw`)
    * Radarcoded DEM (`dem_radar.raw`)
    * AoI in `.shp` format
  * output:
    * Radarcoded DEM cropped to the AoI (`dem_radar.raw`)
    * Geocoded pixel coordinates cropped to the AoI (`lam.raw` and `phi.raw`)
    * Complex interferograms with reference DEM subtracted cropped to the AoI (`cint_srd.raw`)
    * Height-to-phase screens with reference DEM subtracted cropped to the AoI (`h2ph_srd.raw`)
    * Reduced SLCs with reference DEM subtracted cropped to the AoI (`slc_srd.raw`)
    * Line and pixel specification of the crop (`nlines_crop.txt` and `npixels_crop.txt`)
- <b>reduce_slc_python</b>: this job converts the output complex interferograms, height-to-phase screens, geocoded coordinates and mother SLC of `doris_v4` or `doris_v5` into a [sarxarray](https://github.com/TUDelftGeodesy/sarxarray) stack. It then crops all data to a provided AoI. The crop is taken to be the smallest rectangle in line/pixel coordinates that completely encloses the AoI. Finally, it creates the (now resampled and reference DEM-subtracted, i.e.,  _reduced_) SLCs from the cropped complex interferograms and the mother SLC.
  * input:
    * Complex interferograms with reference DEM subtracted (`cint_srd.raw`)
    * Height-to-phase screens with the reference DEM subtracted (`h2ph_srd.raw`)
    * Logs of operations performed (`master.res`/`slave.res`)
    * Geocoded pixel coordinates (`lam.raw` and `phi.raw`)
    * Resampled (S-1 reramped) SLC of the mother image with the reference DEM subtracted (`slave_rsmp.raw` or `slave_rsmp_reramped.raw`)
    * Radarcoded DEM (`dem_radar.raw`)
    * AoI in `.shp` format
  * output:
    * `.zarr` archive with the following fields:
      - variables:
        * `h2ph`: height-to-phase screen with the reference DEM subtracted cropped to the AoI
        * `imag`: imaginary component of the reduced SLCs cropped to the AoI
        * `real`: real component of the reduced SLCs cropped to the AoI
      - coordinates:
        * `azimuth`: azimuth coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `range`: range coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `lat`: latitude coordinates cropped to the AoI
        * `lon`: longitude coordinates cropped to the AoI
        * `time`: epochs of the acquisitions
- <b>merge_to_stack_matlab</b>: this job crops the output SLCs, height-to-phase screens, geocoded coordinates and mother SLC of `snap_permissions` to a provided AoI. The crop is taken to be the smallest rectangle in line/pixel coordinates that completely encloses the AoI. It then creates the (now resampled and reference DEM-subtracted, i.e.,  _reduced_) complex interferograms from the cropped SLCs and the mother SLC, before writing everything to `.raw` format
  * input:
    * `.znap`-archives, one per acquisition, with permissions `775`
    * AoI in `.shp` format
  * output:
    * Radarcoded DEM cropped to the AoI (`dem_radar.raw`)
    * Geocoded pixel coordinates cropped to the AoI (`lam.raw` and `phi.raw`)
    * Complex interferograms with reference DEM subtracted cropped to the AoI (`cint_srd.raw`)
    * Height-to-phase screens with reference DEM subtracted cropped to the AoI (`h2ph_srd.raw`)
    * Reduced SLCs with reference DEM subtracted cropped to the AoI (`slc_srd.raw`)
    * Line and pixel specification of the crop (`nlines_crop.txt` and `npixels_crop.txt`)
- <b>merge_to_stack_python</b>: this job converts the output  SLCs, height-to-phase screens, geocoded coordinates and mother SLC of `snap_permissions` into a [sarxarray](https://github.com/TUDelftGeodesy/sarxarray) stack. It then crops all data to a provided AoI. The crop is taken to be the smallest rectangle in line/pixel coordinates that completely encloses the AoI.
  * input:
    * `.znap`-archives, one per acquisition, with permissions `775`
    * AoI in `.shp` format
  * output:
    * `.zarr` archive with the following fields:
      - variables:
        * `h2ph`: height-to-phase screen with the reference DEM subtracted cropped to the AoI
        * `imag`: imaginary component of the reduced SLCs cropped to the AoI
        * `real`: real component of the reduced SLCs cropped to the AoI
      - coordinates:
        * `azimuth`: azimuth coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `range`: range coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `lat`: latitude coordinates cropped to the AoI
        * `lon`: longitude coordinates cropped to the AoI
        * `time`: epochs of the acquisitions
- <b>isi</b>: this job runs Instantaneous State InSAR on a `.zarr`-archive with a stack of coregistered, resampled, reduced SLCs
  * input:
    * `.zarr` archive with the following fields:
      - variables:
        * `h2ph`: height-to-phase screen with the reference DEM subtracted cropped to the AoI
        * `imag`: imaginary component of the reduced SLCs cropped to the AoI
        * `real`: real component of the reduced SLCs cropped to the AoI
      - coordinates:
        * `azimuth`: azimuth coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `range`: range coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `lat`: latitude coordinates cropped to the AoI
        * `lon`: longitude coordinates cropped to the AoI
        * `time`: epochs of the acquisitions
    * Selection criteria based on user-defined settings in the [CAROLINE parameter file](parameter-file.md) 
  * output:
    * ???
- <b>generate_stm</b>: this job selects PS in a `.zarr`-archive with a stack of coregistered, resampled, reduced SLCs, and then selects partitions per PS based on amplitude behavior.
  * input:
    * `.zarr` archive with the following fields:
      - variables:
        * `h2ph`: height-to-phase screen with the reference DEM subtracted cropped to the AoI
        * `imag`: imaginary component of the reduced SLCs cropped to the AoI
        * `real`: real component of the reduced SLCs cropped to the AoI
      - coordinates:
        * `azimuth`: azimuth coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `range`: range coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `lat`: latitude coordinates cropped to the AoI
        * `lon`: longitude coordinates cropped to the AoI
        * `time`: epochs of the acquisitions
    * Selection criteria based on user-defined settings in the [CAROLINE parameter file](parameter-file.md) 
  * output:
    * `.zarr` archive with the following fields (note: this is in STM format, not in gridded format):
      - variables:
        * `amplitude`: amplitude of the reduced SLCs
        * `complex`: complex value of the reduced SLCs
        * `full_ts_nad`: NAD of the full time series per point
        * `tull_ts_nmad`: NMAD of the full time series per point
        * `h2ph`: height-to-phase screen with the reference DEM subtracted
        * `incremental_nmad` / `recalibration_nmad` / `incremental_nad` / `recalibration_nad`: based on the settings `stm_nad_nmad_increment_mode`_`stm_ps_selection_method`, the [incremental or recalibration](https://github.com/TUDelftGeodesy/DePSI_group/blob/dev/depsi/point_quality.py#L148) NAD or NMAD per point
        * `phase`: phase of the reduced SLCs
        * `pnt_class`: `1` (set ID for Continuously Coherent Point Scatterers, for identification purposes in mixed runs)
        * `sd_amplitude_unnormalized`: unnormalized multiplicative amplitude of the single differences with respect to the specified mother image
        * `sd_complex`: complex phasor with respect to the specified mother image
        * `sd_h2ph`: single difference height-to-phase screen
        * `sd_phase`: phase of the single differences with respect to the specified mother image
        * `time_selection_nad` / `time_selection_nmad`: the time frame used for the selection 
      - optional variables:
        * if `stm_do_partitioning=1`:
          * `breakpoints`: boolean array with `True` if that epoch is selected as a breakpoint (i.e., at that epoch a new partition starts)
          * `partition_id`: unique identifier of each partition
          * other output layers prefixed with `partition` are defined by the [settings](parameter-file.md#generatestm-parameters) `stm_partitioning_undifferenced_output_layers` and `stm_partitioning_single_difference_output_layers`, and yield their respective values per partition (constant across each partition)
        * if `stm_do_outlier_detection=1`:
          * `outliers`: boolean array with `True` if that epoch is identified as an outlier
      - coordinates:
        * `azimuth`: azimuth coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `range`: range coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `lat`: latitude coordinates cropped to the AoI
        * `lon`: longitude coordinates cropped to the AoI
        * `time`: epochs of the acquisitions
        * `days_since_first_img`: number of days of each acquisition since the first acquisition in the image stack
        * `years_since_first_img`: same as `days_since_first_img`, but divided by 365.2425
      - optional coordinates:
        * `rd_x` / `epsg:xxx_x`: x coordinate of requested projection from variable `stm_extra_projection`
        * `rd_y` / `epsg:xxx_y`: y coordinate of requested projection from variable `stm_extra_projection`
- <b>depsi</b>: this job runs the Python implementation of [Delft Persistent Scatterer Interferometry (DePSI)](https://github.com/TUDelftGeodesy/DePSI) on the output of `merge_to_stack_python` or `reduce_slc_python`.
  * input:
    * `.zarr` archive with the following fields:
      - variables:
        * `h2ph`: height-to-phase screen with the reference DEM subtracted cropped to the AoI
        * `imag`: imaginary component of the reduced SLCs cropped to the AoI
        * `real`: real component of the reduced SLCs cropped to the AoI
      - coordinates:
        * `azimuth`: azimuth coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `range`: range coordinates cropped to the AoI (the original origin of the input is retained throughout the crop)
        * `lat`: latitude coordinates cropped to the AoI
        * `lon`: longitude coordinates cropped to the AoI
        * `time`: epochs of the acquisitions
    * Selection criteria based on user-defined settings in the [CAROLINE parameter file](parameter-file.md) 
  * output:
    * Estimated time series of identified persistent scatterers with respect to a reference point, saved in `<AoI_name>_result.zarr`
    * If requested: portal upload csv and json of the above estimated time series
- <b>depsi_matlab</b>: this job runs [Delft Persistent Scatterer Interferometry (DePSI)](https://repository.tudelft.nl/record/uuid:5dba48d7-ee26-4449-b674-caa8df93e71e) on the output of `reduce_slc_matlab`.
    * input:
      * Radarcoded DEM cropped to the AoI (`dem_radar.raw`)
      * Geocoded pixel coordinates cropped to the AoI (`lam.raw` and `phi.raw`)
      * Complex interferograms with reference DEM subtracted cropped to the AoI (`cint_srd.raw`)
      * Height-to-phase screens with reference DEM subtracted cropped to the AoI (`h2ph_srd.raw`)
      * Reconstructed SLCs with reference DEM subtracted cropped to the AoI (`slc_srd.raw`)
      * Line and pixel specification of the crop (`nlines_crop.txt` and `npixels_crop.txt`)
    * output:
      * Estimated time series of identified persistent scatterers with respect to a reference point provided in `<AoI_name>_ref_sel1.raw`
      * Multi-image Reflectivity Map (MRM) of the AoI (`<AoI_name>_mrm.raw`)
- <b>create_mrm</b>: this job converts the MRM produced by `depsi` into `.ras` format for usage in `depsi_post`.
    * input:
      * Multi-image Reflectivity Map (MRM) of the AoI (`<AoI_name>_mrm.raw`) as produced by `depsi`
    * output:
      * Multi-image Reflectivity Map (MRM) of the AoI in `.ras` format
- <b>depsi_post</b>: this job extracts the time series from the `depsi` output into `.csv` format compatible with the web portal, as well as `.mat` files for importing into Matlab for post-processing.
    * input:
      * Estimated time series of identified persistent scatterers with respect to a reference point from `depsi`
      * Multi-image Reflectivity Map (MRM) of the AoI in `.ras` format
    * output:
      * `<AoI_name>_portal.csv` & `<AoI_name>_portal.json`, the two files that will be uploaded to the SkyGeo portal containing the estimated displacement time series per scatterer.
      * A Matlab archive containing the estimated displacement time series and amplitude time series per scatterer.
- <b>set_portal_upload_flag</b>: this job creates a flag for [manage-portal-upload.sh](../scripts/manage-portal-upload.sh) to notify it that a portal layer is ready to be uploaded.
  * input:
    * A directory containing `depsi_post` output
  * output:
    * A `.txt` file in `PORTAL_UPLOAD_FLAG_DIRECTORY` containing a status (`TBD`, To Be Done), the directory containing the output, and the details of the viewer to which the layer should be uploaded.
- <b>create_tarball</b>: this job stores the output of `depsi_post` in a `.tar.gz` tarball archive for convenient downloading and further analysis on a local computer.
  * input:
     * A directory containing `depsi_post` output
  * output:
     * A `.tar.gz` tarball archive with the `depsi_post` output 
- <b>email</b>: this job sends an email containing the details of all processes that have run on this AoI and track. Whether or not a job is included in the email is controlled from [job-definitions.yaml](../config/job-definitions.yaml).
    * input:
      * `submission-log.csv`, containing the job IDs of all submitted jobs.
    * output:
      * An email detailing the details of the AoI, which processes were run successfully and which failed to complete, the links to the output files, and the contents of status files.
