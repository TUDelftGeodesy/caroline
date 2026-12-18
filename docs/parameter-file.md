# The CAROLINE parameter file

In the following section, the symbol `:` is used as a separator for YAML layers. For example, the key `general:project:owner:name` in the YAML looks like
```yaml
general:
  project:
    owner:
      name: "value"
```

Required fields for any AoI are marked with a bold **R**
## General parameters
- `general:active`
  - Function: indicate whether an AoI should be processed. `1` will include the AoI in the live Caroline run, `0` will exclude it.
  - Possible values: `0`, `1`
- **R** `general:project:owner:name`
  - Function: indicate the owner (i.e., the one responsible for this AoI)
  - Possible values: any `string`
- **R** `general:project:owner:email`
  - Function: indicate the email of the project owner
  - Possible values: any `string`
- **R** `general:project:engineer:name`
  - Function: indicate the engineer (i.e., the one responsible for the settings for this AoI)
  - Possible values: any `string`
- **R** `general:project:engineer:email`
  - Function: indicate the email of the project engineer
  - Possible values: any `string`
- **R** `general:project:objective`
  - Function: indicate the objective that is achieved by processing this AoI
  - Possible values: any `string`
- **R** `general:project:notes`
  - Function: indicate any noteworthy settings that are not immediately obvious from `project_objective` but are relevant for interpretation.
  - Possible values: any `string`
- **R** `general:project:three-letter-id`
  - Function: provide an identification means in the [squeue](glossary.md#hpc-functionality) for this AoI when it is processing
  - Possible values: any `string` of exactly three uppercase alphanumeric characters
- `general:input-data:sensor`
  - Function: specify the satellite sensor that should be used, default `'S1'`
  - Possible values: `'S1'`, `'TSX'`, `'ERS'`, `'ENV'`, `'TDX'`, `'PAZ'`, `'RSAT2'`, `'Cosmo'`, `'ALOS2'`
- `general:input-data:polarisation`
  - Function: specify the polarisations that should be processed
  - Possible values: `list` containing a set of the values `'VVVH'` (only Sentinel-1), `'HH'`, `'HV'`, `'VH'`, `'VV'` (non-Sentinel-1). Example `['VVVH']` or `['HH', 'VV']`.
- `general:input-data:product-type`
  - Function: specify the product that should be downloaded in case the job `s1_download` is requested. 
  - Possible values: Default is `"SLC"` since this is what further steps work with, other options can be passed as string. All options are documented by ASF [here](https://github.com/asfadmin/Discovery-asf_search/blob/master/asf_search/constants/PRODUCT_TYPE.py).
- **R** `general:workflow:dependency:aoi-name`
  - Function: allow cross-AoI dependencies (e.g., one coregistration for multiple AoIs)
  - Possible values: empty, or any other AoI where the parameter file `param-file-<AoI>.yaml` exists in [the parameter file repository](https://github.com/TUDelftGeodesy/caroline-parameter-files/tree/main/parameter-files), formatted as `'<AoI>'`, optionally with the `-` character replaced by `_`
- **R** `general:workflow:dependency:input-step`
  - Function: allow cross-AoI dependencies (e.g., one coregistration for multiple AoIs). This is the step that will be used as input, not necessarily the last step in that AoI
  - Possible values: any [job name](glossary.md#jobs)
- **R** `general:workflow:output-steps`
  - Function: specify the desired output jobs
  - Possible values: list of any [job names](glossary.md#jobs)
- `general:workflow:filters:coregistration-mode`
  - Function: switch to select either the coregistration [jobs](glossary.md#jobs) (`snap_prepartation`, `snap_run`, `snap_permissions`) or (`doris`, `doris_cleanup` | `deinsar`)
  - Possible values: `'snap'` or `'doris'` (default)
- `general:workflow:filters:depsi_post-output`
  - Function: switch to select either the [job](glossary.md#jobs) `portal_upload` or `tarball` after running `depsi_post`
  - Possible values: `'csv'` (for `portal_upload`), `'tarball'` (for `tarball`)
- `general:portal:skygeo-customer`:
  - Function: select the `customer` in the URL of the SkyGeo portal. The portal link is https://caroline.portal-tud.skygeo.com/portal/<skygeo_customer>/<skygeo_viewer>/viewers/basic/ . Switching away from the default `caroline` allows sharing specific datasets with customers.
  - Possible values: any `string` containing only alphanumeric lowercase characters, default `'caroline'`
- `general:portal:skygeo-viewer`:
  - Function: select the `viewer` in the URL of the SkyGeo portal. The portal link is https://caroline.portal-tud.skygeo.com/portal/<skygeo_customer>/<skygeo_viewer>/viewers/basic/ .
  - Possible values: any `string` containing only alphanumeric lowercase characters
- `general:shape-file:aoi-name` (machine field)
  - Function: specify the AoI name for the shapefile, typically the same as the AoI name. The shapefile will be saved as `<shapefile_name>_shape.shp`
  - Possible values: any `string` containing lowercase letters and underscores, typically matching the AoI name itself
- `general:shape-file:directory` (machine field)
  - Function: specify the base directory where the shapefile should be stored. 
  - Possible values: `string` with any valid path on Spider. If it does not exist, it will be created. Default is `'/project/caroline/Software/roi/<first step that will be run out of stacks / crops / depsi>/<country_code>_<region_of_interest>'`, where `stacks` indicates `coregistration` and `crops` indicates `reduce_slc_matlab`.
- **R** `general:shape-file:shape-file-link`
  - Function: provide a link to a predetermined shapefile. If this field is provided, the `rectangular-shape-file` keys are ignored
  - Possible values: `''` for rectangular AoI generation, or `string` with any valid path to a shapefile on Spider, including the name of the shapefile itself ending in `.shp`. It is assumed the corresponding `.dbf`, `.prj` and `.shx` also exist with the same name (except the format) in the same directory.
- **R** `general:shape-file:rectangular-shape-file:center-AoI`
  - Function: provide the center coordinate in latitude/longitude for rectangular shapefile generation. Ignored and not required if a shapefile is provided in `general:shape-file:shape-file-link`.
  - Possible values: `list` of two numbers, the first the latitude, the second the longitude. E.g. `[52.371436, 4.897088]` for central Amsterdam.
- **R** `general:shape-file:rectangular-shape-file:AoI-width`
  - Function: specify the east-west AoI size in kilometers for rectangular shapefile generation. Ignored and not required if a shapefile is provided in `general:shape-file:shape-file-link`.
  - Possible values: any positive number, below `50` is recommended for processing time reasons.
- **R** `eneral:shape-file:rectangular-shape-file:AoI-length`
  - Function: specify the north-south AoI size in kilometers for rectangular shapefile generation. Ignored and not required if a shapefile is provided in `general:shape-file:shape-file-link`.
  - Possible values: any positive number, below `50` is recommended for processing time reasons.
- `general:tracks:track` (machine field)
  - Function: this parameter exists for the [scheduler](../caroline/scheduler.py). Any value will be overwritten, so keep it empty.
  - Possible values: `[]` (anything else is overwritten)
- `general:tracks:asc_dsc` (machine field)
  - Function: this parameter exists for the [scheduler](../caroline/scheduler.py). Any value will be overwritten, so keep it empty.
  - Possible values: `[]` (anything else is overwritten)
- `general:tracks:include-tracks`
  - Function: Add any tracks not automatically detected by querying the ASF servers for Sentinel-1 track overlap in the last month. For non-Sentinel-1, add all tracks here.
  - Possible values: `[]`, or list of tracks formatted as `['s1_dsc_t037']`
- `general:tracks:exclude-tracks`
  - Function: Remove any tracks automatically detected by querying the ASF servers for Sentinel-1 track overlap in the last month, but one is not interested in.
  - Possible values: `[]`, or list of tracks formatted as `['s1_dsc_t037']`
- `general:timeframe:start`
  - Function: specify the beginning of the processing interval. This date does not have to be present in the imaging stack, but will be included if it is present.
  - Possible values: `'YYYY-MM-DD'`
- `general:timeframe:end`
  - Function: specify the end of the processing interval. This date does not have to be present in the imaging stack, but will be included if it is present. 
  - Possible values: `'YYYY-MM-DD'`, set to `'9999-12-31'` for live processing.
- `general:timeframe:mother`
  - Function: specify the mother (previously master) of the coregistered image stack. This date does not have to be present in the imaging stack, Caroline will use the first image on or after this date as mother.
  - Possible values: `'YYYY-MM-DD'`
- **R** `general:email:recipients`
  - Function: specify the email addresses of everyone that should be notified of a finished run of this AoI
  - Possible values: `'<email_1>(,<email_2>)*'`, comma-separated emails without spaces. Set to `''` for no email.
- `general:dem:file`
  - Function: specify the absolute path to the DEM file in `.raw` format. This DEM should cover the entire coregistration area (note: this is burstwise for Sentinel-1, so a lot larger than your AoI). Defaults to the Netherlands DEM
  - Possible values: `string` with absolute path to the DEM file, including the DEM filename in `.raw` format
- `general:dem:format`
  - Function: specify the format in which the DEM file is saved.
  - Possible values: `string` with the format, generally `'r4'` (real-4)
- `general:dem:size`
  - Function: specify the number of rows and columns in the DEM
  - Possible values: `list` with two integers: as first element the number of columns (north-south), as second element the number of rows (east-west)
- `general:dem:delta`
  - Function: specify the pixel size of the DEM in degrees
  - Possible values: `list` of two floats: `[delta_latitude, delta_longitude]`
- `general:dem:upperleft`
  - Function: specify the latitude and longitude of the upperleft corner of the DEM.
  - Possible values: `list` of two floats: `[latitude, longitude]`
- `general:dem:nodata`
  - Function: specify the filler value that should be interpreted as 'No data'
  - Possible values: Any number, generally -32768
- `general:steps:*` (machine field)
  - Function: specify which jobs should run, linked to the step keys in [job-definitions.yaml](../config/job-definitions.yaml)


## reduce_slc_matlab parameters

These parameters are used in the job `reduce_slc_matlab`. Defaults in [the default reduce_slc_matlab config file](../config/parameter-files/default-job-param-file-reduce_slc_matlab.yaml).


- `reduce_slc_matlab:general:AoI-name`: 
  - Function: specify the AoI name for the directory naming in the [job](glossary.md#jobs) `reduce_slc_matlab`. For cross-AoI dependencies, specify the same AoI name as the dependency.
  - Possible values: any `string` containing lowercase letters and underscores, typically matching the AoI name itself
- `reduce_slc_matlab:general:directory`
  - Function: specify the base directory where the [job](glossary.md#jobs) `reduce_slc_matlab` should run. 
  - Possible values: `string` with any valid path on Spider. If it does not exist, it will be created. Default is `'/project/caroline/Share/crops'`
- `reduce_slc_matlab:general:partition`
  - Function: specify the partition on which the [job](glossary.md#jobs) `reduce_slc_matlab` should be run
  - Possible values: `'short'` (10h time limit, max 2 jobs), `'normal'` (5 day time limit), `'infinite'` (30 day time limit)
  
## reduce_slc_python parameters

These parameters are used in the job `reduce_slc_python`. Defaults in [the default reduce_slc_python config file](../config/parameter-files/default-job-param-file-reduce_slc_python.yaml).


- `reduce_slc_python:general:AoI-name`: 
  - Function: specify the AoI name for the directory naming in the [job](glossary.md#jobs) `reduce_slc_python`. For cross-AoI dependencies, specify the same AoI name as the dependency.
  - Possible values: any `string` containing lowercase letters and underscores, typically matching the AoI name itself
- `reduce_slc_python:general:directory`
  - Function: specify the base directory where the [job](glossary.md#jobs) `reduce_slc_python` should run. 
  - Possible values: `string` with any valid path on Spider. If it does not exist, it will be created. Default is `'/project/caroline/Share/stacks_zarr'`
- `reduce_slc_python:general:partition`
  - Function: specify the partition on which the [job](glossary.md#jobs) `reduce_slc_python` should be run
  - Possible values: `'short'` (10h time limit, max 2 jobs), `'normal'` (5 day time limit), `'infinite'` (30 day time limit)
- `reduce_slc_python:general:depsi-code-directory`
  - Function: specify where the depsi code is, containing the functionality for `reduce_slc_python`
  - Possible values: `string` with the absolute path to the base directory of `depsi`

## doris_v4 parameters

These parameters are used in the job `doris_v4`. Defaults in [the default doris_v4 config file](../config/parameter-files/default-job-param-file-doris_v4.yaml).


- `doris_v4:general:AoI-name`: 
  - Function: specify the AoI name for the directory naming in the [job](glossary.md#jobs) `doris_v4`. For cross-AoI dependencies, specify the same AoI name as the dependency.
  - Possible values: any `string` containing lowercase letters and underscores, typically matching the AoI name itself
- `doris_v4:general:directory`
  - Function: specify the base directory where the [job](glossary.md#jobs) `doris_v4` should run. 
  - Possible values: `string` with any valid path on Spider. If it does not exist, it will be created. Default is `'/project/caroline/Share/stacks'`
- `doris_v4:general:partition`
  - Function: specify the partition on which the [job](glossary.md#jobs) `doris_v4` should be run
  - Possible values: `'short'` (10h time limit, max 2 jobs), `'normal'` (5 day time limit), `'infinite'` (12 day time limit)
- `doris_v4:general:deinsar-code-directory`
  - Function: specify the absolute path to the DeINSAR code
  - Possible values: `string` with the absolute path to the base directory of `DeInSAR`
- `doris_v4:general:doris-v4-code-directory`
  - Function: specify the absolute path to the Doris v4 code
  - Possible values: `string` with the absolute path to the base directory of `doris_v4`
- `doris_v4:input:data-directories`
  - Function: specify the data directories where the original images are stored (as the non-Sentinel-1 data archive is not sorted in a machine-readable way)
  - Possible values: e.g. `{'tsx_asc_t116': '/project/caroline/Data/radar_data/eurasia/netherlands/tsx/nl_amsterdam_tsx_asc_t116_T171816_171824_007_hh/data_backup'}`, as keys the tracks, as arguments the full path to the data directory, each key on a new line one tab in.
- `doris_v4:doris_v4-settings:do-orbit`
  - Function: specify whether the step `orbit` should be run (note: only for ENV, ERS and RSAT2)
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-crop`
  - Function: specify whether the step `crop` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-tsx-deramp`
  - Function: specify whether the step `tsx-deramp` should be run (note: only for TSX)
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-simamp`
  - Function: specify whether the step `simamp` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-mtiming`
  - Function: specify whether the step `mtiming` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-ovs`
  - Function: specify whether the step `ovs` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-choose-master`
  - Function: specify whether the step `choose-master` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-coarseorb`
  - Function: specify whether the step `coarseorb` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-coarsecorr`
  - Function: specify whether the step `coarsecorr` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:finecoreg:do-finecoreg`
  - Function: specify whether the step `finecoreg` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:finecoreg:finecoreg-mode`
  - Function: specify which version of `finecoreg` should be run
  - Possible values: `'simple'`, `'normal'`
- `doris_v4:doris_v4-settings:do-reltiming`
  - Function: specify whether the step `reltiming` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-dembased`
  - Function: specify whether the step `dembased` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-coregpm`
  - Function: specify whether the step `coregpm` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-resample`
  - Function: specify whether the step `resample` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-tsx-reramp`
  - Function: specify whether the step `tsx-reramp` should be run (note: only for TSX)
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-comprefpha`
  - Function: specify whether the step `comprefpha` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-comprefdem`
  - Function: specify whether the step `comprefdem` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-interferogram`
  - Function: specify whether the step `interferogram` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-subtrrefpha`
  - Function: specify whether the step `subtrrefpha` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-subtrrefdem`
  - Function: specify whether the step `subtrrefdem` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-coherence`
  - Function: specify whether the step `coherence` should be run
  - Possible values: `0`, `1`
- `doris_v4:doris_v4-settings:do-geocoding`
  - Function: specify whether the step `geocoding` should be run
  - Possible values: `0`, `1`

## DePSI parameters

These parameters are used in the job `depsi` (the **Python** implementation of DePSI, not `depsi_matlab`). The values below correspond to the default DePSI configuration. YAML layers are separated by `:` in the parameter names.

### General parameters

* `depsi:general:AoI-name`
  * Function: specify the AoI name used for the DePSI processing directory.
  * Possible values: any AoI name as a `string`, typically matching the name used elsewhere in CAROLINE.
* `depsi:general:directory`
  * Function: specify the base directory for DePSI processing.
  * Possible values: an absolute directory path as a `string`; default `'/project/caroline/Share/projects/**AoI_name**/depsi'` (with the AoI placeholder replaced).
* `depsi:general:partition`
  * Function: specify the SLURM partition on which the `depsi` job runs.
  * Possible values: a valid partition name as a `string`; default `'normal'`.

### DePSI settings: general

* `depsi:depsi-settings:general:models`
  * Function: specify the deformation and elevation model components to estimate.
  * Possible values: a `list` of supported model names; default `['offset', 'velocity', 'height']`.
* `depsi:depsi-settings:general:euclidean-reference-frame-epsg-number`
  * Function: specify the EPSG code of the projected coordinate reference system used for Euclidean coordinates. Its units must be meters.
  * Possible values: an `integer` EPSG code for a suitable meter-based projected CRS; default `28992` (Dutch RD). See [epsg.io](https://epsg.io/) for other regions.
* `depsi:depsi-settings:general:ref-cn`
  * Function: specify how the DePSI reference point is selected, either for all tracks or separately for individual tracks.
  * Possible values: a mapping containing `all` and optionally track-specific keys (e.g., `s1_asc_t088`). Each value can be:
    * `'independent'`: choose a reference point independently for each run, from the nodes of the arc with the lowest amplitude dispersion.
    * `'constant'`: reuse the reference point across consecutive runs of the same track. If no previous run exists, select the first reference point using `'independent'` mode.
    * `[azimuth, range, mode]`: force the reference point to the specified radar pixel coordinates. In `'relative'` mode, coordinates are interpreted relative to the first line/pixel of the crop (corner `(1, 1)`), in `'absolute'` mode they are interpreted in the burst radar coordinate frame that the zarr is in. DePSI raises an error if that point is not selected as a persistent scatterer.
  * Example: `{'all': 'constant', 's1_dsc_t110': [100, 300, 'relative']}`. Track-specific settings override `all`; default `{'all': 'constant'}`.

### PS selection

* `depsi:depsi-settings:ps-selection:method`
  * Function: select the metric used for persistent scatterer (PS) selection.
  * Possible values: `'nad'`, `'nmad'`; default `'nad'`.
* `depsi:depsi-settings:ps-selection:threshold`
  * Function: set the threshold for the selected PS-selection metric.
  * Possible values: a numeric value; default `0.5`.
* `depsi:depsi-settings:ps-selection:chunk-size`
  * Function: specify the chunk size used during PS selection.
  * Possible values: a positive `integer`; default `5000`.
* `depsi:depsi-settings:ps-selection:mode`
  * Function: choose between initialization and full PS selection.
  * Possible values: `'initialization'`, `'full'`; default `'full'`.
* `depsi:depsi-settings:ps-selection:init-settings:start-date`
  * Function: specify the start date for initialization-mode PS selection. Ignored when `mode` is `'full'`.
  * Possible values: a date `string` in `'YYYY-MM-DD'` format; default `'2013-03-01'`.
* `depsi:depsi-settings:ps-selection:init-settings:init-length`
  * Function: specify the length of the initialization period in number of acquisitions. Ignored when `mode` is `'full'`.
  * Possible values: a positive `integer`; default `50`.

### Sidelobe detection

* `depsi:depsi-settings:sidelobe-detection:do-sidelobe-detection`
  * Function: enable or disable sidelobe detection.
  * Possible values: `True`, `False`; default `False`.
* `depsi:depsi-settings:sidelobe-detection:maximum-pixel-distance`
  * Function: specify the maximum pixel separation considered in sidelobe detection.
  * Possible values: a nonnegative number; default `2`.
* `depsi:depsi-settings:sidelobe-detection:minimum-correlation`
  * Function: specify the minimum correlation required to flag a potential sidelobe.
  * Possible values: a number between `0` and `1`; default `0.9`.

### Network formation

* `depsi:depsi-settings:network-formation:coordinate-reference-system:type`
  * Function: specify the coordinate system used for network formation.
  * Possible values: `'radar'` (the configured default); other supported types depend on the DePSI implementation.
* `depsi:depsi-settings:network-formation:coordinate-reference-system:x-label`
  * Function: specify the name of the first coordinate dimension.
  * Possible values: a coordinate-label `string`; default `'azimuth'`.
* `depsi:depsi-settings:network-formation:coordinate-reference-system:y-label`
  * Function: specify the name of the second coordinate dimension.
  * Possible values: a coordinate-label `string`; default `'range'`.
* `depsi:depsi-settings:network-formation:network-settings:method`
  * Function: specify the network formation method.
  * Possible values: `'redundant'` (the configured default); other methods, if supported, depend on the DePSI implementation.
* `depsi:depsi-settings:network-formation:network-settings:minimum-links`
  * Function: specify the minimum number of links used when forming the redundant network.
  * Possible values: a positive `integer`; default `16`.
* `depsi:depsi-settings:network-formation:network-settings:partition-number`
  * Function: specify the number of network partitions.
  * Possible values: a positive `integer`; default `8`.
* `depsi:depsi-settings:network-formation:network-settings:dphase-method`
  * Function: specify how differential phase is computed between network points.
  * Possible values: `'subtract'` (the configured default); other supported methods depend on the DePSI implementation.
* `depsi:depsi-settings:network-formation:arc-settings:minimum-length`
  * Function: specify the minimum allowed arc length.
  * Possible values: a nonnegative number in meters; default `100`.
* `depsi:depsi-settings:network-formation:arc-settings:maximum-length`
  * Function: specify the maximum allowed arc length.
  * Possible values: a positive number in degrees of latitude/longitude; default `0.045`.
* `depsi:depsi-settings:network-formation:arc-settings:quality-threshold`
  * Function: specify the arc quality threshold based on ensemble coherence.
  * Possible values: a number between `0` and `1`; default `0.5`.
* `depsi:depsi-settings:network-formation:periodogram-settings:minimum-iterations`
  * Function: specify the minimum number of iterations for periodogram estimation.
  * Possible values: a positive `integer`; default `10`.

### Atmospheric estimation

* `depsi:depsi-settings:atmosphere:unmodeled-displacement:filter-length`
  * Function: specify the filter length for unmodeled displacement.
  * Possible values: a positive `integer`; default `1` year.
* `depsi:depsi-settings:atmosphere:unmodeled-displacement:sampling-rate`
  * Function: specify the sampling rate used for filtering unmodeled displacement.
  * Possible values: a positive `integer`; default `1000`.
* `depsi:depsi-settings:atmosphere:unmodeled-displacement:filter-type`
  * Function: specify the filter applied to unmodeled displacement.
  * Possible values: `'gaussian'` (the configured default); other supported filters depend on the DePSI implementation.
* `depsi:depsi-settings:atmosphere:kriging:n-nearest-neighbours`
  * Function: specify the number of nearest neighbours used in kriging, or leave the neighbour count unspecified.
  * Possible values: a positive integer or the string `'None'`; default `'None'`.
* `depsi:depsi-settings:atmosphere:kriging:backend`
  * Function: specify the kriging computation backend.
  * Possible values: `'vectorized'` (the configured default); other supported backends depend on the DePSI implementation.
* `depsi:depsi-settings:atmosphere:empirical-variogram:method`
  * Function: select the empirical variogram estimation method.
  * Possible values: `'standard'` (the configured default); other supported methods depend on the DePSI implementation.
* `depsi:depsi-settings:atmosphere:empirical-variogram:number-of-lags`
  * Function: specify the number of lag bins used to estimate the empirical variogram.
  * Possible values: a positive `integer`; default `50`.
* `depsi:depsi-settings:atmosphere:empirical-variogram:cutoff-distance`
  * Function: specify the maximum separation distance included in empirical variogram estimation.
  * Possible values: a positive number; default `10000` meters.
* `depsi:depsi-settings:atmosphere:variogram:model`
  * Function: specify the theoretical variogram model used in atmospheric estimation.
  * Possible values: `'gaussian'` (the configured default); other supported models depend on the DePSI implementation.
* `depsi:depsi-settings:atmosphere:variogram:drift-terms`
  * Function: specify the drift terms included in the spatial model.
  * Possible values: `'regional_linear'` (the configured default); other supported terms depend on the DePSI implementation.

### Densification

* `depsi:depsi-settings:densification:number-of-connections`
  * Function: specify the number of connections used when incorporating additional points into the network.
  * Possible values: a positive `integer`; default `1`. Currently maximum `1` (DePSI v0.2.0)

### Spatiotemporal consistency

* `depsi:depsi-settings:spatiotemporal-consistency:minimum-distance`
  * Function: specify the minimum spatial distance for selecting neighbouring points in the spatiotemporal consistency assessment.
  * Possible values: a nonnegative number in meters; default `30`.
* `depsi:depsi-settings:spatiotemporal-consistency:maximum-distance`
  * Function: specify the maximum spatial distance for selecting neighbouring points in the spatiotemporal consistency assessment.
  * Possible values: a positive number in meters; default `100`.

### Viewing geometry

* `depsi:depsi-settings:viewing-geometry:orbit:mode`
  * Function: specify the acquisition mode used for orbit-based viewing geometry calculations.
  * Possible values: `'IWS'` (the configured default)
* `depsi:depsi-settings:viewing-geometry:orbit:resolution`
  * Function: specify the resolution used in the orbit-based viewing geometry calculation.
  * Possible values: a positive number; default `0.01`.
* `depsi:depsi-settings:viewing-geometry:orbit:filename`
  * Function: specify the orbit configuration file.
  * Possible values: a path `string`; default `'config/drama/S1_XTI.cfg'`.

### Filtering

Filters are numbered consecutively (`filter-1`, `filter-2`, etc.). Each filter specifies a layer and a minimum and maximum accepted value. The default filter is an example intended not to exclude points under normal circumstances.

* `depsi:depsi-settings:filtering:filter-N-layer-name`
  * Function: specify the output layer to which filter `N` is applied.
  * Possible values: a valid output-layer name as a `string`; default for `filter-1` is `'h'`.
* `depsi:depsi-settings:filtering:filter-N-minimum-value`
  * Function: specify the lower accepted value of the selected layer.
  * Possible values: a numeric value; default for `filter-1` is `-2000`.
* `depsi:depsi-settings:filtering:filter-N-maximum-value`
  * Function: specify the upper accepted value of the selected layer.
  * Possible values: a numeric value greater than or equal to the minimum; default for `filter-1` is `15000`.

### Output

* `depsi:depsi-settings:output:csv:produce-csv`
  * Function: enable or disable standard CSV output.
  * Possible values: `0`, `1`; default `0`.
* `depsi:depsi-settings:output:csv:timeseries-projection`
  * Function: specify the projection of displacement time series in standard CSV output.
  * Possible values: `'los'` (line of sight; configured default); `'vertical'`
* `depsi:depsi-settings:output:csv-web-portal:produce-csv-web-portal`
  * Function: enable or disable CSV output formatted for the web portal.
  * Possible values: `0`, `1`; default `1`.
* `depsi:depsi-settings:output:csv-web-portal:timeseries-projection`
  * Function: specify the projection of displacement time series in web-portal CSV output.
  * Possible values: `'los'` (line of sight; configured default); `'vertical'`
* `depsi:depsi-settings:output:shapefile:produce-shapefile`
  * Function: enable or disable shapefile output.
  * Possible values: `0`, `1`; default `0`.
* `depsi:depsi-settings:output:shapefile:projection`
  * Function: specify the coordinate projection used for shapefile output.
  * Possible values: `'RD'` (Dutch national grid; configured default); `'WGS84'`
* `depsi:depsi-settings:output:convex-hull:produce-convex-hull`
  * Function: enable or disable convex-hull output.
  * Possible values: `0`, `1`; default `0`.
* `depsi:depsi-settings:output:convex-hull:projection`
  * Function: specify the coordinate projection used for convex-hull output.
  * Possible values: `'RD'` (Dutch national grid; configured default); `'WGS84'`


## DePSI_matlab parameters

These parameters are used in the job `depsi_matlab`. Defaults in [the default DePSI config file](../config/parameter-files/default-job-param-file-depsi_matlab.yaml)
Most parameters are explained in the [PhD thesis of Freek](https://repository.tudelft.nl/record/uuid:5dba48d7-ee26-4449-b674-caa8df93e71e) using the same naming (underscores and dashes may be swapped). Those that aren't:

- `depsi_matlab:general:AoI-name`: 
  - Function: specify the AoI name for the directory naming in the [jobs](glossary.md#jobs) `depsi_matlab`, `create_mrm`, and `depsi_post`. For cross-AoI dependencies, specify the same AoI name as the dependency.
  - Possible values: any `string` containing lowercase letters and underscores, typically matching the AoI name itself
- `depsi_matlab:general:directory`
  - Function: specify the base directory where the [jobs](glossary.md#jobs) `depsi_matlab`, `create_mrm`, and `depsi_post` should run. 
  - Possible values: `string` with any valid path on Spider. If it does not exist, it will be created. Default is `'/project/caroline/Share/stacks'`
- `depsi_matlab:general:partition`
  - Function: specify the partition on which the [job](glossary.md#jobs) `depsi_matlab` should be run
  - Possible values: `'short'` (10h time limit, max 2 jobs), `'normal'` (5 day time limit), `'infinite'` (12 day time limit)
- `depsi_matlab:general:depsi_matlab-code-directory`
  - Function: specify where the DePSI code is
  - Possible values: `string` with the absolute path to the base directory of `depsi_matlab`
- `depsi_matlab:general:rdnaptrans-directory`
  - Function: specify where the [RDNAPtrans](https://www.nsgi.nl/coordinatenstelsels-en-transformaties/coordinatentransformaties/rdnap-etrs89-rdnaptrans) code is
  - Possible values: `string` with the absolute path to the base directory of RDNAPtrans
- `depsi_matlab:general:geocoding-directory`
  - Function: specify where the Geocoding code is
  - Possible values: `string` with the absolute path to the base directory of Geocoding
- `depsi_matlab:depsi_matlab-settings:general:ref-cn`
  - Function: specify the mode of how the reference point in DePSI should be determined
  - Possible values for the key `all`:
    - `[]` or `'independent'`: consecutive runs are treated as completely independent, and can therefore have different reference points. This can have unintended consequences as the behaviour of the reference point can change drastically. The reference point is determined using the NAD metric.
    - `'constant'`: consecutive runs on the same track use the same reference point, where the first run runs on mode `'independent'` to select a reference point, and further runs retain this point.
    - `[azimuth, range]`: all runs are forced to the specified reference point regardless of what is there. If the reference point is not in the selection, DePSI will throw an error
  - Additionally, one can add keys for individual tracks as new lines one tab in from `ref-cn`. This generates a dictionary that looks like this. `{'s1_asc_t088': 'constant', 's1_dsc_t110': [100, 300], 'all': 'constant'}`. Different behaviours are specified for different tracks. This is almost always necessary for the `[azimuth, range]` mode. If tracks are missing from this specification, the `'all'` key is used for those instead. All of the above options are allowed in this mode as arguments.
- `depsi_matlab:depsi_matlab-settings:psc:do-water-mask`
  - Function: specify whether a water mask should be applied. If it should be applied, a water mask named `water_mask_<depsi_matlab_AoI_name>_<sensor>_<asc_dsc>_t<track:0>3d>.raw` is expected in the water-mask directory in the [configuration file](../config/spider-config.yaml).
  - Possible values: `'yes'`, `'no'`

## ISI parameters

These parameters are used in the job `isi` (Instantaneous State InSAR). The values below correspond to the [default ISI configuration](../config/parameter-files/default-job-param-file-isi.yaml). YAML layers are separated by `:` in the parameter names.

### General parameters

* `isi:general:AoI-name`
  * Function: specify the AoI name used for the ISI processing directory.
  * Possible values: any AoI name as a `string`, typically matching the name used elsewhere in CAROLINE.
* `isi:general:directory`
  * Function: specify the base directory for ISI processing.
  * Possible values: an absolute directory path as a `string`; default `'/project/caroline/Share/projects/**AoI_name**/isi'` (with the AoI placeholder replaced).
* `isi:general:partition`
  * Function: specify the SLURM partition on which the `isi` job runs.
  * Possible values: a valid partition name as a `string`; default `'normal'`.

### PS selection

* `isi:isi-settings:ps-selection:method`
  * Function: specify the quality metric used for the selection of persistent scatterers (PS).
  * Possible values: `'nad'` (normalized amplitude dispersion), `'nmad'` (normalized median absolute deviation); default `'nad'`.
* `isi:isi-settings:ps-selection:threshold`
  * Function: specify the threshold of the quality metric used for PS selection. Scatterers with a quality metric below the threshold are selected.
  * Possible values: a positive `float`; default `0.5`.
* `isi:isi-settings:ps-selection:chunk-size`
  * Function: specify the spatial chunk size of the scatterer time matrix (STM) resulting from PS selection. This parameter affects memory usage and computational performance.
  * Possible values: a positive `integer`; default `5000`.

### Temperature

Temperature observations are used to account for temperature-dependent displacement. Temperature data can be provided through a CSV file, optionally supplemented with observations from weather stations in the Netherlands or Singapore.

* `isi:isi-settings:temperature:mode`
  * Function: specify how the temperature observations are obtained.
  * Possible values:
    * `'csv'`: read temperature observations from the provided CSV file.
    * `'nl'`: supplement the temperature observations for missing days with data from a KNMI weather station in the Netherlands.
    * `'sg'`: supplement the temperature observations for missing days with data from NEA (National Environment Agency) weather stations in Singapore.
  * Default: `'nl'`.
* `isi:isi-settings:temperature:station-code-nl-mode`
  * Function: specify the identification number of the KNMI weather station used to obtain temperature observations for missing days. The corresponding weather station file is retrieved from the CAROLINE contextual data directory. Only used when `mode` is `'nl'`.
  * Possible values: a valid KNMI weather station identification number as an `integer`, see [the KNMI website](https://www.knmi.nl/nederland-nu/klimatologie/daggegevens) for valid values.
* `isi:isi-settings:temperature:station-file-sg-mode`
  * Function: specify the local Excel file containing the Singapore weather station observations. If no file is specified, the observations are downloaded automatically (https://data.gov.sg/datasets/d_66b77726bbae1b33f218db60ff5861f0/view). Only used when `mode` is `'sg'`.
  * Possible values: a `string` with the absolute path to the Excel file, or `None` for automatic downloading.
* `isi:isi-settings:temperature:csv-file-csv-mode`
  * Function: specify the CSV file containing the temperature observations. The file must contain the columns `date` and `temperature`, with one row per day. Missing days can be supplemented with weather station observations when `mode` is `'nl'` or `'sg'`.
  * Possible values: a `string` with the absolute path to the CSV file.

### Initialization

* `isi:isi-settings:initialization:length`
  * Function: specify the length of the initialization period in number of acquisitions, starting from the first acquisition in the stack.
  * Possible values: a positive `integer`; default `50`.
* `isi:isi-settings:initialization:quality:key`
  * Function: specify the data variable with dimensions `space` and `time` from which the selected quality metric (NAD or NMAD) and the corresponding phase standard deviation are computed.
  * Possible values: a valid data variable name as a `string`; default `'amplitude'`.
* `isi:isi-settings:initialization:quality:method`
  * Function: select the quality metric used to estimate the phase noise during initialization.
  * Possible values: `'nad'` (normalized amplitude dispersion), `'nmad'` (normalized median absolute deviation of amplitude); default `'nad'`.
* `isi:isi-settings:initialization:arc-mode`
  * Function: specify which arcs are used during initialization.
  * Possible values:
    * `'network'`: use the arcs of the formed network (`stm_arcs`).
    * `'reference'`: use arcs connecting points to the reference point.
    * `'all'`: use arcs between all pairs of the selected points (`stm_pnts`).
  * Default: `'network'`.
* `isi:isi-settings:initialization:lambda-method`
  * Function: specify the integer ambiguity resolution method for the LAMBDA method used during initialization.
  * Possible values:
    * `1`: integer least squares (ILS).
    * `2`: integer rounding.
    * `3`: integer bootstrapping.
    * `4`: partial ambiguity resolution (PAR).
    * `5`: integer least squares (ILS) with a ratio test.
  * Default: `3`.

### Stochastic model

#### Initialization

These parameters specify the standard deviations of the model parameters in the stochastic model used for the LAMBDA method during initialization.

* `isi:isi-settings:stochastic-model:initialization:sigma-values:offset`
  * Function: specify the standard deviation of the displacement offset.
  * Possible values: a positive number in meters (m); default `0.001`.
* `isi:isi-settings:stochastic-model:initialization:sigma-values:velocity`
  * Function: specify the standard deviation of the constant displacement velocity.
  * Possible values: a positive number in meters per year (m/yr); default `0.0001`.
* `isi:isi-settings:stochastic-model:initialization:sigma-values:cross-range`
  * Function: specify the standard deviation of the cross-range position.
  * Possible values: a positive number in meters (m); default `5.0`.
* `isi:isi-settings:stochastic-model:initialization:sigma-values:thermal`
  * Function: specify the standard deviation of the thermal expansion coefficient.
  * Possible values: a positive number in meters per Kelvin (m/K); default `0.00005`.

#### Update

These parameters specify the stochastic properties of the instantaneous velocity in the smoothness doublet used during the update stage of the ISI solution.

* `isi:isi-settings:stochastic-model:update:smoothness-doublet:instantaneous-velocity-sigma`
  * Function: specify the predefined standard deviation of the instantaneous displacement velocity.
  * Possible values: a positive number in meters per year (m/yr); default `0.005`.
* `isi:isi-settings:stochastic-model:update:smoothness-doublet:correlation-time`
  * Function: specify the predefined correlation time of the instantaneous displacement velocity.
  * Possible values: a positive `integer` in days; default `30`.

### Sidelobe detection

* `isi:isi-settings:sidelobe-detection:do-sidelobe-detection`
  * Function: enable or disable sidelobe detection.
  * Possible values: `True`, `False`; default `False`.
* `isi:isi-settings:sidelobe-detection:maximum-pixel-distance`
  * Function: specify the maximum pixel separation considered in sidelobe detection.
  * Possible values: a nonnegative number; default `2`.
* `isi:isi-settings:sidelobe-detection:minimum-correlation`
  * Function: specify the minimum correlation required to flag a potential sidelobe.
  * Possible values: a number between `0` and `1`; default `0.9`.

### Network formation

* `isi:isi-settings:network-formation:coordinate-reference-system:type`
  * Function: specify the coordinate system used for network formation.
  * Possible values: `'radar'` (the configured default); other supported types depend on the DePSI implementation.
* `isi:isi-settings:network-formation:coordinate-reference-system:x-label`
  * Function: specify the name of the first coordinate dimension.
  * Possible values: a coordinate-label `string`; default `'azimuth'`.
* `isi:isi-settings:network-formation:coordinate-reference-system:y-label`
  * Function: specify the name of the second coordinate dimension.
  * Possible values: a coordinate-label `string`; default `'range'`.
* `isi:isi-settings:network-formation:network-settings:method`
  * Function: specify the network formation method.
  * Possible values: `'redundant'` (the configured default); other methods, if supported, depend on the DePSI implementation.
* `isi:isi-settings:network-formation:network-settings:minimum-links`
  * Function: specify the minimum number of links used when forming the redundant network.
  * Possible values: a positive `integer`; default `16`.
* `isi:isi-settings:network-formation:network-settings:partition-number`
  * Function: specify the number of network partitions.
  * Possible values: a positive `integer`; default `8`.
* `isi:isi-settings:network-formation:network-settings:dphase-method`
  * Function: specify how differential phase is computed between network points.
  * Possible values: `'subtract'` (the configured default); other supported methods depend on the DePSI implementation.
* `isi:isi-settings:network-formation:arc-settings:minimum-length`
  * Function: specify the minimum allowed arc length.
  * Possible values: a nonnegative number in meters; default `100`.
* `isi:isi-settings:network-formation:arc-settings:maximum-length`
  * Function: specify the maximum allowed arc length.
  * Possible values: a positive number in degrees of latitude/longitude; default `0.045`.
* `isi:isi-settings:network-formation:arc-settings:quality-threshold`
  * Function: specify the arc quality threshold based on ensemble coherence.
  * Possible values: a number between `0` and `1`; default `0.5`.
* `isi:isi-settings:network-formation:periodogram-settings:minimum-iterations`
  * Function: specify the minimum number of iterations for periodogram estimation.
  * Possible values: a positive `integer`; default `10`.

### Viewing geometry

* `isi:isi-settings:viewing-geometry:orbit:mode`
  * Function: specify the acquisition mode used for orbit-based viewing geometry calculations.
  * Possible values: `'IWS'` (the configured default)
* `isi:isi-settings:viewing-geometry:orbit:resolution`
  * Function: specify the resolution used in the orbit-based viewing geometry calculation.
  * Possible values: a positive number; default `0.01`.
* `isi:isi-settings:viewing-geometry:orbit:filename`
  * Function: specify the orbit configuration file.
  * Possible values: a path `string`; default `'config/drama/S1_XTI.cfg'`.

## DePSI_post parameters

These parameters are used in the job `depsi_post`. Defaults in [the default DePSI_post config file](../config/parameter-files/default-job-param-file-depsi_post.yaml)
Most parameters are explained in [How to DePSI-post](https://sites.google.com/site/radarcitg/resources/software/howto-depsi-post-proc?authuser=0) (underscores and dashes may be swapped). Note that some of these settings are preset for the Caroline processing flow and are thus not in the Caroline parameter file. Those that aren't in the Howto:

- `depsi:general:partition`
  - Function: specify the partition on which the [job](glossary.md#jobs) `depsi_post` should be run
  - Possible values: `'short'` (10h time limit, max 2 jobs), `'normal'` (5 day time limit), `'infinite'` (12 day time limit)
- `depsi_post:general:depsi_post-code-directory`
  - Function: specify where the DePSI code is
  - Possible values: `string` with the absolute path to the base directory of `depsi_post`
- `depsi_post:general:cpxfiddle-directory`
  - Function: specify where the cpxfiddle executable is
  - Possible values: `string` with the absolute path to `cpxfiddle`


## Doris_v5 parameters
These parameters are used in the job `doris_v5`. Defaults in [the default doris_v5 config file](../config/parameter-files/default-job-param-file-doris_v5.yaml).

- `doris_v5:general:AoI-name`: 
  - Function: specify the AoI name for the directory naming in the [jobs](glossary.md#jobs) `doris_v5` and `doris_v5_cleanup`. For cross-AoI dependencies, specify the same AoI name as the dependency.
  - Possible values: any `string` containing lowercase letters and underscores, typically matching the AoI name itself
- `doris_v5:general:directory`
  - Function: specify the base directory where the [jobs](glossary.md#jobs) `doris_v5` and `doris_v5_cleanup` should run. 
  - Possible values: `string` with any valid path on Spider. If it does not exist, it will be created. Default is `'/project/caroline/Share/stacks'`
- `doris_v5:general:partition`
  - Function: specify the partition on which the [job](glossary.md#jobs) `doris_v5` should be run
  - Possible values: `'short'` (10h time limit, max 2 jobs), `'normal'` (5 day time limit), `'infinite'` (12 day time limit)
- `doris_v5:general:code-directory`
  - Function: specify the location of the Doris code.
  - Possible values: `string` with absolute path to the base of the Doris v5 code
- `doris_v5:doris_v5-settings:do-coarse-orbits`
  - Function: specify whether the Doris step `coarse_orbits` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-deramp`
  - Function: specify whether the Doris step `deramp` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-reramp`
  - Function: specify whether the Doris step `reramp` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-fake-fine-coreg-bursts`
  - Function: specify whether the Doris step `fake_fine_coreg_bursts` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-fake-master-resample`
  - Function: specify whether the Doris step `fake_master_resample` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-dac-bursts`
  - Function: specify whether the Doris step `dac_bursts` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-fake-coreg-bursts`
  - Function: specify whether the Doris step `fake_coreg_bursts` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-resample`
  - Function: specify whether the Doris step `resample` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-reramp2`
  - Function: specify whether the Doris step `reramp` should be run (the second time it appears in the parameter file)
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-interferogram`
  - Function: specify whether the Doris step `interferogram` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-compref-phase`
  - Function: specify whether the Doris step `compref_phase` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-compref-dem`
  - Function: specify whether the Doris step `compref_dem` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-coherence`
  - Function: specify whether the Doris step `coherence` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-esd`
  - Function: specify whether the Doris step `esd` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-network-esd`
  - Function: specify whether the Doris step `network_esd` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-ESD-correct`
  - Function: specify whether the Doris step `ESD_correct` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-combine-master`
  - Function: specify whether the Doris step `combine_master` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-combine-slave`
  - Function: specify whether the Doris step `combine_slave` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-ref-phase`
  - Function: specify whether the Doris step `ref_phase` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-ref-dem`
  - Function: specify whether the Doris step `ref_dem` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-phasefilt`
  - Function: specify whether the Doris step `phasefilt` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-calc-coordinates`
  - Function: specify whether the Doris step `calc_coordinates` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-multilooking`
  - Function: specify whether the Doris step `multilooking` should be run
  - Possible values: `0`, `1`
- `doris_v5:doris_v5-settings:do-unwrap`
  - Function: specify whether the Doris step `unwrap` should be run
  - Possible values: `0`, `1`


## generate_stm parameters 
These parameters are used in the job `generate_stm`. Defaults in [the default generate_stm config file](../config/parameter-files/default-job-param-file-generate_stm.yaml).


- `generate_stm:general:AoI-name`: 
  - Function: specify the AoI name for the directory naming in the [job](glossary.md#jobs) `generate_stm`. For cross-AoI dependencies, specify the same AoI name as the dependency.
  - Possible values: any `string` containing lowercase letters and underscores, typically matching the AoI name itself
- `generate_stm:general:directory`
  - Function: specify the base directory where the [job](glossary.md#jobs) `generate_stm` should run. 
  - Possible values: `string` with any valid path on Spider. If it does not exist, it will be created. Default is `'/project/caroline/Share/stms_zarr'`
- `generate_stm:general:partition`
  - Function: specify the partition on which the [job](glossary.md#jobs) `generate_stm` should be run
  - Possible values: `'short'` (10h time limit, max 2 jobs), `'normal'` (5 day time limit), `'infinite'` (12 day time limit)
- `generate_stm:general:depsi-code-directory`
  - Function: specify where the depsi code is, containing the functionality for `generate_stm`
  - Possible values: `string` with the absolute path to the base directory of `depsi`

- `generate_stm:generate_stm-settings:ps-selection:mode`
  - Function: specify the mode to be used for the time frame selection during the PS selection
  - Possible values: `'full'` (full time series), `'initialization'` (using part of the time series defined by `stm_start_date_ps_selection` and `stm_initialization_length`)
- `generate_stm:generate_stm-settings:ps-selection:init-settings:start-date`
  - Function: specify the start date of the time frame to be used for PS selection in `initialization` mode
  - Possible values: `'YYYY-MM-DD'`
- `generate_stm:generate_stm-settings:ps-selection:init-settings:initialization-length`
  - Function: specify the length of the time frame to be used for PS selection in `initialization` mode
  - Possible values: any positive integer (# of epochs), or `'YYYY-MM-DD'` (end date)
- `generate_stm:generate_stm-settings:ps-selection:method`
  - Function: specify the method to be used for the PS selection
  - Possible values: `'nmad'`, `'nad'` 
- `generate_stm:generate_stm-settings:ps-selection:threshold`
  - Function: set the threshold for when a point is considered a PS (all PS below the threshold are accepted)
  - Possible values: any positive `float` 
- `generate_stm:generate_stm-settings:incremental-statistics:increment-mode`
  - Function: specify the mode to add either the [incremental or recalibration](https://github.com/TUDelftGeodesy/DePSI/blob/caroline-clone-branch/depsi/point_quality.py#L148) NAD or NMAD (based on `stm_ps_selection_method`)
  - Possible values: `'incremental'` (update every epoch), `'recalibration'` (update every `stm_nad_nmad_recalibration_jump_size` epochs)
- `generate_stm:generate_stm-settings:incremental-statistics:recal-jump-size`
  - Function: specify the jump size to be used for `recalibration` mode for the updating NAD or NMAD
  - Possible values: any positive integer
- `generate_stm:generate_stm-settings:single-differences:mother`
  - Function: specify the mother epoch for single difference computations
  - Possible values: `'auto'` (uses the mother from the input `.zarr` archive), `'YYYY-MM-DD'`
- `generate_stm:generate_stm-settings:extra-projection`
  - Function: specify an extra projection to project the geolocation coordinates into
  - Possible values: `'RD'` (Dutch Rijksdriehoek, Netherlands only), `'EPSG:###'` (any code works), `''` (no new projection)
- `generate_stm:generate_stm-settings:partitioning:do-partitioning`
  - Function: switch to do or not do partitioning in time
  - Possible values: `0`, `1`
- `generate_stm:generate_stm-settings:partitioning:search-method`
  - Function: specify the method to search for the partitions
  - Possible values: `'pelt'`, `'binseg'`
- `generate_stm:generate_stm-settings:partitioning:cost-function`
  - Function: specify the cost function in the partition search
  - Possible values: `'l2'`
- `generate_stm:generate_stm-settings:partitioning:db-mode`
  - Function: specify whether or not to do the partition search on the Decibel scale
  - Possible values: `0` (advised), `1`
- `generate_stm:generate_stm-settings:partitioning:min-partition-length`
  - Function: specify the minimum number of acquisitions per partition
  - Possible values: any positive integer
- `generate_stm:generate_stm-settings:partitioning:undifferenced-output-lyrs`
  - Function: specify the output data layers per partition using the undifferenced input data
  - Possible values: `list` containing a subset of the following: `'nad'`, `'nmad'`, `mad`, `'quality_nmad_2sigma'`, `'quality_nmad_mean'`, `'quality_nad_2sigma'`, `'quality_nad_mean'`, `'amplitude_mean'`, `'amplitude_sigma'`, `'amplitude_median'`.
- `generate_stm:generate_stm-settings:partitioning:single-difference-output-lyrs`
  - Function: specify the output data layers per partition using the input data with a single difference in time with respect to `stm_single_difference_mother`
  - Possible values: `list` containing a subset of the following: `'nad'`, `'nmad'`, `mad`, `'quality_nmad_2sigma'`, `'quality_nmad_mean'`, `'quality_nad_2sigma'`, `'quality_nad_mean'`, `'amplitude_mean'`, `'amplitude_sigma'`, `'amplitude_median'`.
- `generate_stm:generate_stm-settings:outlier-detection:do-outlier-detection`
  - Function: switch to do or not do outlier detection in time
  - Possible values: `0`, `1`
- `generate_stm:generate_stm-settings:outlier-detection:window-size`
  - Function: specify the size of the rolling window across which the statistics are computed to determine whether or not an observation is an outlier
  - Possible values: any positive integer
- `generate_stm:generate_stm-settings:outlier-detection:db-mode`
  - Function: specify whether or not to do outlier detection on the Decibel scale
  - Possible values: `0`, `1` (advised)
- `generate_stm:generate_stm-settings:outlier-detection:n-sigma`
  - Function: specify the minimum number of sigma deviation from the median of the observations in the window before an observation is considered an outlier
  - Possible values: any positive `float` (advised 3)


## merge_to_stack_matlab parameters

These parameters are used in the job `merge_to_stack_matlab`. Defaults in [the default merge_to_stack_matlab config file](../config/parameter-files/default-job-param-file-merge_to_stack_matlab.yaml).


- `merge_to_stack_matlab:general:AoI-name`: 
  - Function: specify the AoI name for the directory naming in the [job](glossary.md#jobs) `merge_to_stack_matlab`. For cross-AoI dependencies, specify the same AoI name as the dependency.
  - Possible values: any `string` containing lowercase letters and underscores, typically matching the AoI name itself
- `merge_to_stack_matlab:general:directory`
  - Function: specify the base directory where the [job](glossary.md#jobs) `merge_to_stack_matlab` should run. 
  - Possible values: `string` with any valid path on Spider. If it does not exist, it will be created. Default is `'/project/caroline/Share/crops'`
- `merge_to_stack_matlab:general:partition`
  - Function: specify the partition on which the [job](glossary.md#jobs) `merge_to_stack_matlab` should be run
  - Possible values: `'short'` (10h time limit, max 2 jobs), `'normal'` (5 day time limit), `'infinite'` (30 day time limit)
- `merge_to_stack_matlab:general:depsi-code-directory`
  - Function: specify where the depsi code is, containing the functionality for `merge_to_stack_matlab`
  - Possible values: `string` with the absolute path to the base directory of `depsi`

## merge_to_stack_python parameters

These parameters are used in the job `merge_to_stack_python`. Defaults in [the default merge_to_stack_python config file](../config/parameter-files/default-job-param-file-merge_to_stack_python.yaml).


- `merge_to_stack_python:general:AoI-name`: 
  - Function: specify the AoI name for the directory naming in the [job](glossary.md#jobs) `merge_to_stack_python`. For cross-AoI dependencies, specify the same AoI name as the dependency.
  - Possible values: any `string` containing lowercase letters and underscores, typically matching the AoI name itself
- `merge_to_stack_python:general:directory`
  - Function: specify the base directory where the [job](glossary.md#jobs) `merge_to_stack_python` should run. 
  - Possible values: `string` with any valid path on Spider. If it does not exist, it will be created. Default is `'/project/caroline/Share/stacks_zarr'`
- `merge_to_stack_python:general:partition`
  - Function: specify the partition on which the [job](glossary.md#jobs) `merge_to_stack_python` should be run
  - Possible values: `'short'` (10h time limit, max 2 jobs), `'normal'` (5 day time limit), `'infinite'` (12 day time limit)
- `merge_to_stack_python:general:depsi-code-directory`
  - Function: specify where the depsi code is, containing the functionality for `merge_to_stack_python`
  - Possible values: `string` with the absolute path to the base directory of `depsi`
