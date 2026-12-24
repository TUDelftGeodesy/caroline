# Changelog


All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added:
- 

### Changed:
- Simon (and his email) have been changed to Freek (and his email) in the email generation, `scripts/email-log.sh`, `scripts/manage-portal-upload.sh`, and the example parameter file
- Simon has been removed as repository admin and moved to the 'previous developers' section

### Fixed:
- 

### Removed:
- 

## [v5.2.0] - 21-Dec-2026

### Added:
- Automated KNMI download
- `ISI` job running Instantaneous State InSAR

### Fixed:
- `njobs_snap` now properly fills in `proj_module`
- `scripts/email-log.sh` now properly loads the virtual environment
- `prepare_doris_v4` now calls the correct polarisation key and data directory key
- `prepare_doris_v4` now reads all DEM fields

### Removed:
- Outdated information on how to add an AoI, replaced by a link to the parameter file repository with correct information

## [v5.1.21] - 15-Dec-2026

### Added:
- Shapefiles now generate when the scheduler is called on parameter files added manually

### Changed:
- Calling `spider_install.sh` without a config file will no longer default to the live configuration, and instead throw an error
- The style of this changelog

### Fixed:
- Chunking in DePSI is now explicitly forced before saving, before parameter estimation, and after point filters

## [v5.1.20](https://github.com/TUDelftGeodesy/caroline/tree/b7589cfd0e7cee0a9d6bf9ca9d8e147857a3ca8a) (10-12-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/aa3aed7527b28254e1a9a79fad5086932e10ef9b...b7589cfd0e7cee0a9d6bf9ca9d8e147857a3ca8a))

### Added:
- Function `check_zarr_writing` for preparing zarr storage writing.

### Changed:
- Updated two templates `reduce-slc-python.py` and `merge-to-stack-python.py` to support append writing to zarr storage.

## [v5.1.19](https://github.com/TUDelftGeodesy/caroline/tree/aa3aed7527b28254e1a9a79fad5086932e10ef9b) (07-Dec-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/5047646e54a21962ffb7357d7e06b3849c559bd6...aa3aed7527b28254e1a9a79fad5086932e10ef9b))

### Fixed
- Reference points are now properly handled and propagated in the DePSI job

## [v5.1.18](https://github.com/TUDelftGeodesy/caroline/tree/5047646e54a21962ffb7357d7e06b3849c559bd6) (07-Dec-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/dbe8be71d0f5925d2888629cdb6df68e306d4137...5047646e54a21962ffb7357d7e06b3849c559bd6))

### Changed
- Increase no-worker timeout limit to 24 hours due to large amount of workers being requested in new workflows


## [v5.1.17](https://github.com/TUDelftGeodesy/caroline/tree/dbe8be71d0f5925d2888629cdb6df68e306d4137) (07-Dec-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/14aaf565a35ac5ea0060786e9132b835aa8c8ab1...dbe8be71d0f5925d2888629cdb6df68e306d4137))

### Fixed
- Infinite loop relating to YAML installation is removed by using a bootstrapping installation environment

### Removed
- Call to `~/.bashrc` in the imports

## [v5.1.16](https://github.com/TUDelftGeodesy/caroline/tree/14aaf565a35ac5ea0060786e9132b835aa8c8ab1) (04-Dec-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/7bc2e4cf9e2e17bae9c268ef12bdd17ce90a41eb...14aaf565a35ac5ea0060786e9132b835aa8c8ab1))

### Fixed
- `sarxarray` dependency is relinked to PyPI

## [v5.1.15](https://github.com/TUDelftGeodesy/caroline/tree/7bc2e4cf9e2e17bae9c268ef12bdd17ce90a41eb) (03-Dec-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/18a708635c274ff0c9a23bc9c06751b2cac1d310...7bc2e4cf9e2e17bae9c268ef12bdd17ce90a41eb))

### Fixed
- DePSI now re-finds the reference point for the first-order network, and remembers this into the densification

## [v5.1.14](https://github.com/TUDelftGeodesy/caroline/tree/18a708635c274ff0c9a23bc9c06751b2cac1d310) (03-Dec-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/7f71a0bde8e56594997d1e85dd4cb81cd0da4e5c...18a708635c274ff0c9a23bc9c06751b2cac1d310))

### Fixed
- DePSI now unifies chunks before entering densification

## [v5.1.13](https://github.com/TUDelftGeodesy/caroline/tree/7f71a0bde8e56594997d1e85dd4cb81cd0da4e5c) (03-Dec-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/b78850298d0ab8a5c0207fde78088963cf2d03b8...7f71a0bde8e56594997d1e85dd4cb81cd0da4e5c))

### Added
- DePSI now closes the client

### Fixed
- All instances of `client.close()` are now wrapped in a `try`/`except TimeoutError` to prevent timeouts due to large graphs


## [v5.1.12](https://github.com/TUDelftGeodesy/caroline/tree/b78850298d0ab8a5c0207fde78088963cf2d03b8) (27-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/586c7c6adeb5f3fb01e0dfe5c0d302b7cc7eefcb...b78850298d0ab8a5c0207fde78088963cf2d03b8))

### Fixed
- Reference points in DePSI now have an indicator on whether they're absolute radar coordinates or relative radar coordinates (with respect to the corner of the crop, which is (1, 1) by Matlab convention)

## [v5.1.11](https://github.com/TUDelftGeodesy/caroline/tree/586c7c6adeb5f3fb01e0dfe5c0d302b7cc7eefcb) (27-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/ebce9ffacc7bd0832d7ee200a1aecdd7a65b0acf...586c7c6adeb5f3fb01e0dfe5c0d302b7cc7eefcb))

### Changed
- Dependency on `sarxarray` is now on `v1.4.3`
- Writing chunks in `merge_to_stack_python` and `reduce_slc_python` (and input into `DePSI`) are now `{azimuth: 400, range: 800, time: 50}` instead of `{azimuth: 4000, range: 4000, time: 1}`

### Fixed
- `merge_to_stack_python` no longer writes `amplitude` and `phase` layers as `real` and `imag` are also readily available
- `.zarr` encoding is now uniformly in version 2

## [v5.1.10](https://github.com/TUDelftGeodesy/caroline/tree/ebce9ffacc7bd0832d7ee200a1aecdd7a65b0acf) (20-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/768ab91bd2e18f6e70d0f042ed3c3fec90c209a0...ebce9ffacc7bd0832d7ee200a1aecdd7a65b0acf))

### Added
- [scripts/serve-docs.sh](scripts/serve-docs.sh) to easily serve the documentation to a local server
- Documentation hooks to allow for linking outside the `docs` folder

### Changed
- Instead of manually building the docs and then serving them, this is now compiled into one script: [scripts/serve-docs.sh](scripts/serve-docs.sh). The documentation has been updated accordingly

### Fixed
- `mkdocs serve` command works again
- Broken links in (deprecated) documentation have been fixed
- `mkdocs` now uses the same handling as GitHub of underscores in section header labels (i.e., ignore them)

## [v5.1.9](https://github.com/TUDelftGeodesy/caroline/tree/768ab91bd2e18f6e70d0f042ed3c3fec90c209a0) (20-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/709073f730b65d4aac3708dfe4f46d221d773e7d...768ab91bd2e18f6e70d0f042ed3c3fec90c209a0))

### Fixed
- KML no longer loads an entire SNAP stack into memory

## [v5.1.8](https://github.com/TUDelftGeodesy/caroline/tree/709073f730b65d4aac3708dfe4f46d221d773e7d) (20-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/ca1a78ef1be33c56dfe28d12aa29849a0bf6a8c8...709073f730b65d4aac3708dfe4f46d221d773e7d))

### Changed
- Email text is now cleaner
- Email header now indicates whether or not a run failed

## [v5.1.7](https://github.com/TUDelftGeodesy/caroline/tree/ca1a78ef1be33c56dfe28d12aa29849a0bf6a8c8) (19-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/1de1fc6c7a258553b0caccc4becba017e48e3036...ca1a78ef1be33c56dfe28d12aa29849a0bf6a8c8))

### Fixed
- Doris v5 result directories are now editable by non-creator accounts as well


## [v5.1.6](https://github.com/TUDelftGeodesy/caroline/tree/1de1fc6c7a258553b0caccc4becba017e48e3036) (19-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/35f6e4b758e537b95c50b57dabe7adcb36fec81f...1de1fc6c7a258553b0caccc4becba017e48e3036))

### Added
- `gdal-prep` dependency group

### Changed
- During installation the virtual environment is now updated twice, once to prepare for gdal and once with gdal
- `sarxarray` dependency is temporarily linked to GitHub repo instead of pypi due to syncing issues

### Fixed
- GDAL now compiles properly with the presence of `setuptools` and `wheel`



## [v5.1.5](https://github.com/TUDelftGeodesy/caroline/tree/35f6e4b758e537b95c50b57dabe7adcb36fec81f) (19-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/d28040f9b66480dcd6905a6d7abb644182667863...35f6e4b758e537b95c50b57dabe7adcb36fec81f))

### Added
- Plugin installer now updates remote refs to the repositories

### Changed
- Bitbucket dependencies now request from `ssh.bitbucket.org` instead of `bitbucket.org`


## [v5.1.4](https://github.com/TUDelftGeodesy/caroline/tree/d28040f9b66480dcd6905a6d7abb644182667863) (18-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/c6066f1dd3fe3d4f62b76686e3d3ea82014895b5...d28040f9b66480dcd6905a6d7abb644182667863))

### Fixed
- `preparation.prepare_depsi` now properly reads out the mother epoch and res files from Doris v5 and Doris v4

## [v5.1.3](https://github.com/TUDelftGeodesy/caroline/tree/c6066f1dd3fe3d4f62b76686e3d3ea82014895b5) (16-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/cbce18adaf4e44f50a6f641e52d3f1478a256018...c6066f1dd3fe3d4f62b76686e3d3ea82014895b5))

### Added
- Explicit loading of `proj/8.2.1`
- `modules:PROJ_MODULE` in the [spider-config.yaml](config/spider-config.yaml) and [spider-test-config.yaml](config/spider-test-config.yaml)

### Changed
- Dependency on `caroline-download` is now on v0.2.0rc3


## [v5.1.2](https://github.com/TUDelftGeodesy/caroline/tree/cbce18adaf4e44f50a6f641e52d3f1478a256018) (16-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/c9a23fc2240e43415af87e19605c703a46f62f55...cbce18adaf4e44f50a6f641e52d3f1478a256018))

### Changed
- Default DEM changed to `/project/caroline/Share/dem/netherlands_srtm_extended_filled/netherlands_SRTM_extended_filled.raw`

## [v5.1.1](https://github.com/TUDelftGeodesy/caroline/tree/c9a23fc2240e43415af87e19605c703a46f62f55) (13-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/aea6ba1937772a2cfd93a6b4c41af182fa615d4b...c9a23fc2240e43415af87e19605c703a46f62f55))

### Changed
- gdal module is now `gdal/3.4.1-alma9` instead of `gdal/3.4.1-alma9-2` because of clash with Python 3.14

## [v5.1.0](https://github.com/TUDelftGeodesy/caroline/tree/aea6ba1937772a2cfd93a6b4c41af182fa615d4b) (11-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/c1e6cce950ad9b71998393c1a69bdffaca52fc5d...aea6ba1937772a2cfd93a6b4c41af182fa615d4b))


### Added
- `depsi` job, running [Python DePSI](https://github.com/TUDelftGeodesy/DePSI)

### Changed
- The default path is now to run Python DePSI instead of Matlab DePSI

### Fixed
- Reverted memory requirement for non-Rome jobs back to 8GB from 12GB to reflect cluster status
- Memory requirement is now specified using `--mem-per-cpu` instead of `--mem` to avoid dynamically updating node requests

## [v5.0.3](https://github.com/TUDelftGeodesy/caroline/tree/c1e6cce950ad9b71998393c1a69bdffaca52fc5d) (03-Nov-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/47d6f6b46c57dc25d9e0846c91eaf204e0f8a28c...c1e6cce950ad9b71998393c1a69bdffaca52fc5d))

### Added
- Explicit dependency on `jpy` in the `plugins` optional dependency group

### Changed
- Python3 module used is now 3.14.10 after support for 3.10.X was dropped
  - This has been adapted in [spider-config.yaml](config/spider-config.yaml), [spider-test-config.yaml](config/spider-test-config.yaml), and [imports.sh](scripts/imports.sh)
- The default values for `CAROLINE_VIRTUAL_ENVIRONMENT_DIRECTORY` in [spider-config.yaml](config/spider-config.yaml) and [spider-test-config.yaml](config/spider-test-config.yaml) have been renamed to specify the Python version used

### Fixed
- `_setup_esa_snappy` in [spider_install.sh](caroline/spider_install.py) no longer assumes Python 3.10, and instead reads from the environment variables
- [config.py](caroline/config.py) can now return the virtual environment directory without the package `yaml` (as this package is contained in the virtual environment, and was erroneously assumed to be part of the base distribution)

## [v5.0.2](https://github.com/TUDelftGeodesy/caroline/tree/47d6f6b46c57dc25d9e0846c91eaf204e0f8a28c) (29-Oct-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/6a3f707b64836bc7fdd80e8573e14d49c236e60c...47d6f6b46c57dc25d9e0846c91eaf204e0f8a28c))

### Added
- [Configuration directory](config) is now retained during `pip install`
- Safeguard in `parameter_file.generate_full_parameter_file` for the instance where the workflow parameters have not been set by the user, with a clear error description


### Changed
- Dependency on `snap-run` is now an optional dependency in group `private`, so that the repository is installable without access to this repository
- The automatically generated virtual environment now installs the optional dependency group `private` as well
- If Caroline is installed through `pip install` instead of through [spider_install.sh](spider-install.sh), the configuration detects this and figures out the correct installation location instead

### Removed
- Support for Python 3.10, as dependency sarxarray does not support Python 3.10 anymore

## [v5.0.1](https://github.com/TUDelftGeodesy/caroline/tree/6a3f707b64836bc7fdd80e8573e14d49c236e60c) (29-Oct-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/f70e7319b2a95ba2c4269523c712b6bc68a12c9e...6a3f707b64836bc7fdd80e8573e14d49c236e60c))

### Added
- Automatically generated `--mem=XXG` to all submitted jobs, taking into account the Rome cluster

### Changed
- Dependency on `sarxarray` bumped to at least `v1.4.1` such that the `first_range_time_burstwise` metadata field is generated by `sarxarray.from_znap()`

### Fixed
- If `first_range_time` does not exist in the SNAP metadata, this field is reconstructed from `first_range_time_burstwise` instead
- `SNAP` no longer uses `ulimit -Sv` as the Java core is not compatible with this command

### Removed
- All `--mem-per-cpu=XX` from the additional `sbatch-args` in [job-definitions.yaml](config/job-definitions.yaml), as these are not compatible with `--mem=XXG`


## [v5.0.0](https://github.com/TUDelftGeodesy/caroline/tree/f70e7319b2a95ba2c4269523c712b6bc68a12c9e) (06-Oct-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/d65b06d237101e9412b06498a4ea2c519878d6b8...f70e7319b2a95ba2c4269523c712b6bc68a12c9e))

### Changed
- `generate_partitioned_stm` has been renamed to `generate_stm`
- `snap_fix_permissions` has been renamed to `snap_cleanup` (abbr. `SC`)

## [v4.1.3](https://github.com/TUDelftGeodesy/caroline/tree/d65b06d237101e9412b06498a4ea2c519878d6b8) (05-Oct-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/e7af2070b621e803104e70c088d069d3c2fb5e2d...d65b06d237101e9412b06498a4ea2c519878d6b8))

### Added
- [README](patches/README.md) in the patches directory with the dual purpose of explaining how the directory works and the directory not being empty, thus not causing a crash when copying

### Changed
- Plugin `depsi_post_v2.1.4.0` now references tag `v2.1.4.1` containing the updates from patches

### Removed
- Patches to `depsi_v2.2.1.1` and `depsi_post_v2.1.4.0` (merged into their respective repositories)

## [v4.1.2](https://github.com/TUDelftGeodesy/caroline/tree/e7af2070b621e803104e70c088d069d3c2fb5e2d) (01-Oct-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/96e2f91d169598311129f271d3faf1eff36da917...e7af2070b621e803104e70c088d069d3c2fb5e2d))

### Changed
- Plugins `cpxfiddle`, `depsi_v2.2.1.1`, `geocoding_v0.9`, `rdnaptrans` moved from `tarball` plugin to `github` plugin, with each in their own private repository within `TUDelftGeodesy`
- Parameter `depsi_post:general:cpxfiddle-directory`: default changed from `'**CAROLINE_PLUGINS_DIRECTORY**/cpxfiddle'` to `'**CAROLINE_PLUGINS_DIRECTORY**/cpxfiddle/cpxfiddle'` to reflect new repository state

### Fixed
- Installation no longer crashes if no `github` or `tarball` plugins exist

## [v4.1.1](https://github.com/TUDelftGeodesy/caroline/tree/96e2f91d169598311129f271d3faf1eff36da917) (29-Sep-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/dabf402171cf01887f4c8d32b3f33e7bc8d57138...96e2f91d169598311129f271d3faf1eff36da917))

### Changed
- `snap` now runs on 16 CPUs instead of 12

## [v4.1.0](https://github.com/TUDelftGeodesy/caroline/tree/dabf402171cf01887f4c8d32b3f33e7bc8d57138) (29-Sep-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/116e9fc9beec8dc57165fc2c096da0b60ce7415c...dabf402171cf01887f4c8d32b3f33e7bc8d57138))

### Added
- Dependency on the public repository [DePSI](https://github.com/TUDelftGeodesy/DePSI), on the branch `caroline-clone-branch`

### Changed
- Parameter `merge_to_stack_python:depsi_group-code-directory` renamed to `merge_to_stack_python:depsi-code-directory`
- Parameter `merge_to_stack_matlab:depsi_group-code-directory` renamed to `merge_to_stack_matlab:depsi-code-directory`
- Parameter `reduce_slc_python:depsi_group-code-directory` renamed to `reduce_slc_python:depsi-code-directory`
- Parameter `generate_partitioned_stm:depsi_group-code-directory` renamed to `generate_partitioned_stm:depsi-code-directory`
- Default for parameter `merge_to_stack_python:depsi-code-directory` changed from `**CAROLINE_PLUGINS_DIRECTORY**/DePSI_group` to `**CAROLINE_PLUGINS_DIRECTORY**/DePSI`
- Default for parameter `merge_to_stack_matlab:depsi-code-directory` changed from `**CAROLINE_PLUGINS_DIRECTORY**/DePSI_group` to `**CAROLINE_PLUGINS_DIRECTORY**/DePSI`
- Default for parameter `reduce_slc_python:depsi-code-directory` changed from `**CAROLINE_PLUGINS_DIRECTORY**/DePSI_group` to `**CAROLINE_PLUGINS_DIRECTORY**/DePSI`
- Default for parameter `generate_partitioned_stm:depsi-code-directory` changed from `**CAROLINE_PLUGINS_DIRECTORY**/DePSI_group` to `**CAROLINE_PLUGINS_DIRECTORY**/DePSI`

### Removed
- Dependency on the private repository DePSI_group, replaced by the public repository [DePSI](https://github.com/TUDelftGeodesy/DePSI)
- Optional `plugins` dependency on `scipy` and `ruptures`, as these are already requested through the dependency on [DePSI](https://github.com/TUDelftGeodesy/DePSI)

## [v4.0.1](https://github.com/TUDelftGeodesy/caroline/tree/116e9fc9beec8dc57165fc2c096da0b60ce7415c) (28-Sep-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/c9f7b7d368cc1b0305c6808d4ff0e7759df7f8b2...116e9fc9beec8dc57165fc2c096da0b60ce7415c))

### Added
- Documentation on how to update the changelog

### Fixed
- AoI name is read in properly again into `depsi_post` output generation

## [v4.0.0](https://github.com/TUDelftGeodesy/caroline/tree/c9f7b7d368cc1b0305c6808d4ff0e7759df7f8b2) (22-Sep-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/888f022ba797e4cb63b5904854efacbdc4cc9f6c...c9f7b7d368cc1b0305c6808d4ff0e7759df7f8b2))

### Changed
- `crop_to_raw` has been renamed to `reduce_SLC_matlab` (abbr. `RM`)
- `crop_to_zarr` has been renamed to `reduce_SLC_python` (abbr. `RP`)
- `znap_to_raw` has been renamed to `merge_to_stack_matlab` (abbr. `MM`)
- `znap_to_zarr` has been renamed to `merge_to_stack_python` (abbr. `MP`)
- `doris` has been renamed to `doris_v5` 
- `deinsar` has been renamed to `doris_v4`
- `doris_cleanup` has been renamed to `doris_v5_cleanup`
- `snap_run` has been renamed to `snap` (abbr. `SN`)
- `snap_permissions` has been renamed to `snap_fix_permissions` (abbr. `SF`)
- `depsi` has been renamed to `depsi_matlab` (abbr. `DM`)
- `stm_generation` has been renamed to `generate_partitioned_stm` (abbr. `GS`)
- `mrm` has been renamed to `create_mrm` (abbr. `CM`)
- `tarball` has been renamed to `create_tarball` (abbr. `CT`)
- `portal_upload` has been renamed to `set_portal_upload_flag`
- The Coregistration submodule and Cropping submodule have been merged into the Stack Generation submodule
- `asf_search` dependency version bumped to `v13.0.0` to avoid an error being thrown during `utils.identify_s1_orbits_in_aoi`
- All instances of job names in variable names have been replaced by their new names
- The parameter group `stm_generation:stm_generation-settings:ps-selection:initialization-settings` has been renamed to `generate_partitioned_stm:generate_partitioned_stm-settings:ps-selection:init-settings`
- The parameter `stm_generation:stm_generation-settings:ps-selection:initialization-settings:initialization-length` has been renamed to `generate_partitioned_stm:generate_partitioned_stm-settings:ps-selection:init-settings:init-length`
- The parameter `stm_generation:stm_generation-settings:partitioning:undifferenced-output-layers` has been renamed to `generate_partitioned_stm:generate_partitioned_stm-settings:partitioning:undifferenced-output-lyrs`
- The parameter `stm_generation:stm_generation-settings:partitioning:single-difference-output-layers` has been renamed to `generate_partitioned_stm:generate_partitioned_stm-settings:partitioning:single-difference-output-lyrs`
- The parameter `stm_generation:stm_generation-settings:incremental-statistics:recalibration-jump-size` has been renamed to `generate_partitioned_stm:generate_partitioned_stm-settings:incremental-statistics:recal-jump-size`

### Fixed
- Separate `create_mrm` and `depsi_post` on one side, and `set_portal_upload_flag` on the other side into different step machine fields, so that it is possible to run `depsi_post` without pushing to the portal


## [v3.2.3](https://github.com/TUDelftGeodesy/caroline/tree/888f022ba797e4cb63b5904854efacbdc4cc9f6c) (28-Aug-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/e46493f87582bfbdb2a8ae17dd46da4879538b27...888f022ba797e4cb63b5904854efacbdc4cc9f6c))

### Changed
- `snap_run` now runs on 12 cores instead of 8

## [v3.2.2](https://github.com/TUDelftGeodesy/caroline/tree/e46493f87582bfbdb2a8ae17dd46da4879538b27) (07-Aug-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/d7a236c3a1a1464d77e26d7f1a37f4ef833818ad...e46493f87582bfbdb2a8ae17dd46da4879538b27))

### Fixed
- The scheduler no longer crashes if it encounters a half-downloaded raw SLC zipfile without a corresponding json file

## [v3.2.1](https://github.com/TUDelftGeodesy/caroline/tree/d7a236c3a1a1464d77e26d7f1a37f4ef833818ad) (06-Aug-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/b3f16de51dd5c94f9ab8a1a9010210314ee3ba92...d7a236c3a1a1464d77e26d7f1a37f4ef833818ad))

### Changed
- `snap_run` is now constrained to the Rome part of the Spider cluster (with more memory)

## [v3.2.0](https://github.com/TUDelftGeodesy/caroline/tree/b3f16de51dd5c94f9ab8a1a9010210314ee3ba92) (05-Aug-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/bbe7d9d25ab08ebd5d724313ef5ec2d006cb0c8e...b3f16de51dd5c94f9ab8a1a9010210314ee3ba92))

### Added
- `znap_to_zarr` and `znap_to_raw` jobs
- Dependency on the `DePSI_group` repository on the branch `caroline-clone-branch`

### Changed
- `sarxarray` dependency now requires at least version `1.4.0b2`
- Overview KML now includes snap-generated coregistered stacks
- `general:workflow:filters:s1-coregistration-mode` renamed to `general:workflow:filters:coregistration-mode`

### Fixed
- All jobs in a list of requirements in the [job definitions](config/job-definitions.yaml) are now checked instead of just the first one when determining the correct jobs for the requested workflow.
- Handle case where zero jobs are necessary in a job array to explicitly not submit a job array but rather a single job

## [v3.1.2](https://github.com/TUDelftGeodesy/caroline/tree/bbe7d9d25ab08ebd5d724313ef5ec2d006cb0c8e) (17-Jul-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/73187d7db6cea90d02e4d3f2e61a3dea0a910e50...bbe7d9d25ab08ebd5d724313ef5ec2d006cb0c8e))

### Added
- Module name variables in [spider-config.yaml](config/spider-config.yaml) and [spider-test-config.yaml](config/spider-test-config.yaml)

### Changed
- `gdal` module now defaults to `gdal/3.4.1-alma9-2`
- Modules in all jobs are now read from the config file instead of being hardcoded
- Modules used in the scripts in [scripts](scripts) and in [spider-install.sh](spider-install.sh) are now imported from [imports.sh](scripts/imports.sh) to have them centralized at one location

## [v3.1.1](https://github.com/TUDelftGeodesy/caroline/tree/73187d7db6cea90d02e4d3f2e61a3dea0a910e50) (22-May-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/180a98d5ed017d7e91b6f2d18df1354f77bbbdee...73187d7db6cea90d02e4d3f2e61a3dea0a910e50))

### Fixed
- Emails are now sent from the `spider.surfsara.nl` domain instead of `surf.nl` domain to match the internal signature and prevent them getting being labeled as phishing by the TU Delft email servers

## [v3.1.0](https://github.com/TUDelftGeodesy/caroline/tree/180a98d5ed017d7e91b6f2d18df1354f77bbbdee) (04-Mar-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/95f66a6c273473ba6e0906925a5eee60d2696484...180a98d5ed017d7e91b6f2d18df1354f77bbbdee))

### Added:
- `snap_preparation`, `snap_run`, and `snap_cleanup` jobs
- Support for jobarray submission, including the determination of how many jobs the jobarray will need
- Jobarray and subjob definitions in [the glossary](docs/glossary.md)
- Jobarray [development documentation](docs/development.md)
- Support for the Rome cluster which has 16GB memory per core instead of 12GB
- Temporary storage directory in the [config](config/spider-config.yaml)
- `general:workflow:filters:s1-coregistration-mode` key, allowing for toggling between `"doris"` and `"snap"`
- In [job-definitions.yaml](config/job-definitions.yaml), the keys `job-array:run-as-array` (`True`/`False`) and `job-array:njobs-in-array-function` (used to determine how many jobs the jobarray will need)
- `snap_toolbox` plugin (clone from [snap-coregistration](https://github.com/TUDelftGeodesy/snap-coregistration))
- [snap-coregistration](https://github.com/TUDelftGeodesy/snap-coregistration) dependency
- `snap/12.0.0` module system requirement
- Clarification on how to detect and debug faulty orbit data being ingested from [step.esa.int](https://step.esa.int/auxdata/orbits/Sentinel-1/RESORB/)

### Fixed:
- `extract_all_values_and_paths_from_dictionary` in [utils.py](caroline/utils.py) no longer returns a faulty path when multiple keys are present at a location which is not the base of the dictionary tree
- General memory limit now set to 12GB per core instead of 8GB

## [v3.0.13](https://github.com/TUDelftGeodesy/caroline/tree/95f66a6c273473ba6e0906925a5eee60d2696484) (04-Mar-2026, [diff](https://github.com/TUDelftGeodesy/caroline/compare/cecb5d0e408d5dfe79e3f7cfa162a649c5fdda19...95f66a6c273473ba6e0906925a5eee60d2696484))

### Fixed:
- `doris_cleanup`, `portal_upload`, `tarball`, and `email` no longer request `--qos=long` from the SLURM system on the `short` partition.

## [v3.0.12](https://github.com/TUDelftGeodesy/caroline/tree/cecb5d0e408d5dfe79e3f7cfa162a649c5fdda19) (18-Dec-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/0bda0247b64ae9ec9458e17b170cd0679f02e8cb...cecb5d0e408d5dfe79e3f7cfa162a649c5fdda19))

### Added:
- `crop_to_zarr` now also reads `dem_radar.raw` into an elevation layer called `h`.


## [v3.0.11](https://github.com/TUDelftGeodesy/caroline/tree/0bda0247b64ae9ec9458e17b170cd0679f02e8cb) (17-Dec-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/d884a04d0478230ce7a64bc159527b7f6997e3a9...0bda0247b64ae9ec9458e17b170cd0679f02e8cb))

### Changed:
- `depsi:depsi-settings:general:run-mode` now defaults to `validation` instead of `normal` (this outputs amplitude information).


## [v3.0.10](https://github.com/TUDelftGeodesy/caroline/tree/d884a04d0478230ce7a64bc159527b7f6997e3a9) (17-Dec-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/6543634985e0be7fdaf3cf09202f031f584f3396...d884a04d0478230ce7a64bc159527b7f6997e3a9))

### Fixed:
- `find-new-insar-files.sh` will now take new directories that lack orbit data with it to the next check if the reference timestamp file is updated (by updating the timestamps of the relevant `*.json` files)


## [v3.0.9](https://github.com/TUDelftGeodesy/caroline/tree/6543634985e0be7fdaf3cf09202f031f584f3396) (27-Nov-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/07b3e59109de44d5c223806757416a132514f112...6543634985e0be7fdaf3cf09202f031f584f3396))

### Added:
- `s1_download` will now perform a ZIP-file integrity check after the call to `caroline-download` completes. If incomplete downloads are found, those are removed and the call to `caroline-download` is re-initiated. If this loop repeats over 20 times, `s1_download` aborts with exit code `5` to prevent infinite loops. 

### Fixed:
- `s1_download` will now return exit code 5 instead of 0 if the download fails prematurely

## [v3.0.8](https://github.com/TUDelftGeodesy/caroline/tree/07b3e59109de44d5c223806757416a132514f112) (17-Nov-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/414af778adff2e0d2dea270fd6b0ad446e885095...07b3e59109de44d5c223806757416a132514f112))

### Fixed:
- KML generation no longer crashes on job submissions where the job ID failed to be returned

## [v3.0.7](https://github.com/TUDelftGeodesy/caroline/tree/414af778adff2e0d2dea270fd6b0ad446e885095) (14-Nov-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/8913bf2250f8797cd9f59e3a101c0e781cb79887...414af778adff2e0d2dea270fd6b0ad446e885095))

### Fixed:
- Height-to-phase files are now assigned to the correct date in `crop_to_zarr` (used to be shifted by one after the mother epoch, causing NaNs at the last epoch)
- Non-S1 `crop_to_zarr` now splits the mother image search line on the correct tickmark (" instead of ')

## [v3.0.6](https://github.com/TUDelftGeodesy/caroline/tree/8913bf2250f8797cd9f59e3a101c0e781cb79887) (02-Oct-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/60631e5f91055dfea63166edfe985488f4f8645a...8913bf2250f8797cd9f59e3a101c0e781cb79887))

### Fixed:
- DePSI-post no longer crashes on very large AoIs

## [v3.0.5](https://github.com/TUDelftGeodesy/caroline/tree/60631e5f91055dfea63166edfe985488f4f8645a) (02-Oct-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/1184328f7f84f6734f581ae9d5604fdf1b4e3c13...60631e5f91055dfea63166edfe985488f4f8645a))

### Added:
- `read_shp_extent` is now able to extract the geometry of MultiPolygons

## [v3.0.4](https://github.com/TUDelftGeodesy/caroline/tree/1184328f7f84f6734f581ae9d5604fdf1b4e3c13) (30-Sep-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/c536dd68d3c38d6f06f18e74139048087d14c1ba...1184328f7f84f6734f581ae9d5604fdf1b4e3c13))

### Changed:
- Default for `map-to-vert` in DePSI-post is now `0` instead of `1` (thus Line of Sight)

### Fixed:
- Descending orbits are now specified with `'desc'` instead of `'dsc'` in the orbit parameter in DePSI.


## [v3.0.3](https://github.com/TUDelftGeodesy/caroline/tree/c536dd68d3c38d6f06f18e74139048087d14c1ba) (23-Sep-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/25e0fffeb360e1674881b0ee6f4e298dbc80fe2b...c536dd68d3c38d6f06f18e74139048087d14c1ba))

### Changed:
- Increased the `infinite` partition time-out from 12 to 30 days (since the reasoning for 12 day limits has been obsolete since [v2.3.4](https://github.com/TUDelftGeodesy/caroline/tree/52193011493b2681a7264a3a2be6f6458f940b59))

## [v3.0.2](https://github.com/TUDelftGeodesy/caroline/tree/25e0fffeb360e1674881b0ee6f4e298dbc80fe2b) (02-Sep-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/7720af88c66954384a000d4f08738d297660654e...25e0fffeb360e1674881b0ee6f4e298dbc80fe2b))

### Changed:
- Increased the number of workers for `crop_to_zarr` from 8 to 12 to avoid memory issues

### Fixed:
- The checks in `stm_generation` for partitioning and outlier detection now check strings against strings instead of floats


## [v3.0.1](https://github.com/TUDelftGeodesy/caroline/tree/7720af88c66954384a000d4f08738d297660654e) (06-Aug-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/62524d51bc4d1c40015eb775f8b66553e4daa0f3...7720af88c66954384a000d4f08738d297660654e))

### Fixed:
- The scheduler dependency manager is now also checking for `YAML` parameter files instead of `txt`

## [v3.0.0](https://github.com/TUDelftGeodesy/caroline/tree/62524d51bc4d1c40015eb775f8b66553e4daa0f3) (05-Aug-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/66b7601d2345567ee0e6d3d2d8c595a58ac00fe1...62524d51bc4d1c40015eb775f8b66553e4daa0f3))

### Added:
- Default parameter files per job (and a general one for general settings and a machine one for fields you are not supposed to touch)
- An example user [parameter file](config/parameter-files/example-user-param-file-nl_amsterdam.yaml) for Amsterdam, with all fields required at minimum
- The installation will verify the parameter files and throw errors if required fields are missing or illegal fields are added
- The installation now specifies which tracks it adds to the area-track-lists

### Changed:
- Parameter files are now in `YAML` format instead of `txt`
- The `read_parameter_file` function in [io.py](caroline/io.py) now traverses through the YAML keys with the `:` separator (e.g. given the parameter file `p={'a': {'b': 1}}`, submitting the key `a:b` will return `p['a']['b']`, in this case `1`)
- The user no longer specifies which steps to run, but rather which output is wanted and input is provided. CAROLINE will figure out itself which jobs it needs to run to achieve the desired output(s).

### Fixed:
- The maximum memory for jobs without a SLURM-cluster is properly read in again
- Crashed emails now send the full traceback instead of just the last line
- On test installations, the plugins are now linked to the testing versions instead of the live versions by default in all parameter files (unless manually overwritten by the parameter file)

### Removed:
- The live parameter files (migrated to https://github.com/TUDelftGeodesy/caroline-parameter-files (a private repo))

## [v2.4.7](https://github.com/TUDelftGeodesy/caroline/tree/66b7601d2345567ee0e6d3d2d8c595a58ac00fe1) (15-Jul-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/d4b82b3e99c06fa298fcd95b3ff748160da07f00...66b7601d2345567ee0e6d3d2d8c595a58ac00fe1))

### Changed:
- Updated `caroline-download` to `v0.2.0rc2`, prioritising EODAG over ASF_search.


## [v2.4.6](https://github.com/TUDelftGeodesy/caroline/tree/d4b82b3e99c06fa298fcd95b3ff748160da07f00) (14-Jul-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/7ad01c464f9eca051728a30fb2a9923454eacfee...d4b82b3e99c06fa298fcd95b3ff748160da07f00))

### Changed:
- Shapefile output is disabled in `depsi_post` on all AoIs to prevent memory errors


## [v2.4.5](https://github.com/TUDelftGeodesy/caroline/tree/7ad01c464f9eca051728a30fb2a9923454eacfee) (09-Jul-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/7cffe1701a72100022b91094ab6655624ec885e3...7ad01c464f9eca051728a30fb2a9923454eacfee))

### Added:
- `bash-file-slurm-cluster` key in [job-definitions.yaml](config/job-definitions.yaml), and its subkeys `slurm-cluster-n-workers` (the amount of workers) and `slurm-cluster-worker-time` (the time limit per worker)

### Changed:
- The CLI for [config.py](caroline/config.py) now allows `config.py requested_parameter [config-file] [flatten] [null-value]` instead of `config.py requested_parameter [config-file]`
- The CLI for [config.py](caroline/config.py) now allows the `:` character in the requested parameter, which can be used to traverse through keys in configuration files (e.g. `"jobs:crop_to_zarr:bash-file:bash-file-slurm-cluster:slurm-cluster-n-workers"` will return the value of the key `slurm-cluster-n-workers` for the `crop_to_zarr` job). If the key cannot be found, the null-value (user-definable) will be returned, default `None`.

### Fixed:
- The number of SLURM cluster workers is taken into account in the 8GB per core memory limit (each worker has 4 cores, so an additional 32GB per worker is allowed)
- `bash-file-directory-is-reusable` key from [job-definitions.yaml](config/job-definitions.yaml) is now in the documentation

## [v2.4.4](https://github.com/TUDelftGeodesy/caroline/tree/7cffe1701a72100022b91094ab6655624ec885e3) (09-Jul-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/6352102043d95557d1bbdd025c62953eee8bdb18...7cffe1701a72100022b91094ab6655624ec885e3))

### Fixed:
- Portal layers that are uploaded to the SkyGeo portal are now moved away from the limited storage on `\tmp` to an archive directory with more space after they have been added to the correct portal

## [v2.4.3](https://github.com/TUDelftGeodesy/caroline/tree/6352102043d95557d1bbdd025c62953eee8bdb18) (08-Jul-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/01e0d9d201657723ecd2b2bf044e662752d60536...6352102043d95557d1bbdd025c62953eee8bdb18))

### Added:
- `id_jakarta_short` AoI

### Changed:
- `sg_singapore` now forces track `s1_dsc_t018`


## [v2.4.2](https://github.com/TUDelftGeodesy/caroline/tree/01e0d9d201657723ecd2b2bf044e662752d60536) (08-Jul-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/a2ffe822ff927b9f04b1363e1eb573273739118a...01e0d9d201657723ecd2b2bf044e662752d60536))

### Added:
- Force-starting can now be done from the command line when calling `run-caroline.sh` (`run-caroline.sh <AoI_name> <track>`)


## [v2.4.1](https://github.com/TUDelftGeodesy/caroline/tree/a2ffe822ff927b9f04b1363e1eb573273739118a) (07-Jul-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/52335f4ca962261a878fa6f571329968c03f2cd0...a2ffe822ff927b9f04b1363e1eb573273739118a))

### Fixed:
- `gr_santorini` now plots in WGS84 instead of RD on the portal.

## [v2.4.0](https://github.com/TUDelftGeodesy/caroline/tree/52335f4ca962261a878fa6f571329968c03f2cd0) (07-Jul-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/ce16194ed1fd975b497cc1e2f09137ea15a553bc...52335f4ca962261a878fa6f571329968c03f2cd0))

### Added:
- `stm_generation` job
- [.pptx](docs/assets/Caroline_drawings.pptx) used to generate the image in [architecture.md](docs/architecture.md#current-architecture-overview).

### Fixed:
- `crop_to_zarr` now generates in the correct directory instead of in `crop_to_raw`'s directories.
- `crop_to_zarr`'s documentation no longer refers to Re-SLC


## [v2.3.13](https://github.com/TUDelftGeodesy/caroline/tree/ce16194ed1fd975b497cc1e2f09137ea15a553bc) (02-Jul-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/b58137efb9ad9e7a497372fe7d8cb3e0d20cda46...ce16194ed1fd975b497cc1e2f09137ea15a553bc))

### Changed:
- `crop_to_zarr` now runs on 8 cores instead of 4.

## [v2.3.12](https://github.com/TUDelftGeodesy/caroline/tree/b58137efb9ad9e7a497372fe7d8cb3e0d20cda46) (01-Jul-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/275e2c121796aae162acae6c0b183100ac5e8322...b58137efb9ad9e7a497372fe7d8cb3e0d20cda46))

### Changed:
- `crop_to_raw` now runs on 8 cores instead of 2.
- `mrm` now runs on 4 cores instead of 1.

## [v2.3.11](https://github.com/TUDelftGeodesy/caroline/tree/275e2c121796aae162acae6c0b183100ac5e8322) (01-Jul-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/0432f4e019521d70c51098950885cea481810fac...275e2c121796aae162acae6c0b183100ac5e8322))

### Changed:
- Memory is now restricted to 8GB per requested core per job.

## [v2.3.10](https://github.com/TUDelftGeodesy/caroline/tree/0432f4e019521d70c51098950885cea481810fac) (30-Jun-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/932c7ef92da31256770dbacb7be084c38abc6940...0432f4e019521d70c51098950885cea481810fac))

### Changed:
- Daniel now receives emails from the `gr_santorini` AoI.

## [v2.3.9](https://github.com/TUDelftGeodesy/caroline/tree/932c7ef92da31256770dbacb7be084c38abc6940) (25-Jun-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/0024c05a028ff2454075f9a0ca51de4c50e26491...932c7ef92da31256770dbacb7be084c38abc6940))

### Changed:
- `depsi` and `depsi_post` now run on 8 cores instead of 1 and 4, respectively, to increase the allowed memory usage.


## [v2.3.8](https://github.com/TUDelftGeodesy/caroline/tree/0024c05a028ff2454075f9a0ca51de4c50e26491) (11-Jun-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/36e845e8b69cab89872f050065b3b55bbb7cf0d0...0024c05a028ff2454075f9a0ca51de4c50e26491))

### Added:
- `CAROLINE_PUBLIC_LOG_DIRECTORY` keyword to the configuration files

### Changed:
- Process logs are no longer appended to the email but rather stored in the `Public` folder, to which a link is provided in the email.

### Fixed:
- The installation no longer crashes if ASF encounters a `TimeoutError` or `asf_search.exceptions.ASFSearchError`


## [v2.3.7](https://github.com/TUDelftGeodesy/caroline/tree/36e845e8b69cab89872f050065b3b55bbb7cf0d0) (26-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/a0cb0dbe64b7a73229e049185f95b3843eb956da...36e845e8b69cab89872f050065b3b55bbb7cf0d0))

### Added:
- The coverage of the detected original SLCs intersecting with the AoI during the determination of the intersecting tracks during installation is now plotted in a KML.
- Non-Sentinel-1 AoIs now show up in the overview KML
- The overview KML now specifies storage space used for SLCs, coregistered stacks, and AoIs (including all jobs)
- The overview KML now specifies total processing time for AoIs
- The overview KML now specifies if an AoI is active or not

### Changed:
- The live run now stores its overview KMLs in the `Public` repository accessible from https://public.spider.surfsara.nl/project/caroline/caroline
- The overview KML now specifies what is happening much more concisely
- The [Adding an AoI](docs/development.md#adding-a-new-aoi) section now specifies to look for already coregistered stacks in the KML in the Public folder

### Fixed:
- The scheduler now ignores dependencies on inactive and download-only AoIs when submitting new jobs
- AoIs `nl_limburg`, `nl_groningen`, `nl_veenweiden` and `nl_schoonebeek` now properly reflect their dependency on AoI `be_lu_nl_benelux`

## [v2.3.6](https://github.com/TUDelftGeodesy/caroline/tree/a0cb0dbe64b7a73229e049185f95b3843eb956da) (26-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/ff1906c0fe7a2a6c5c1b1446e38cc722b6e078c4...a0cb0dbe64b7a73229e049185f95b3843eb956da))

### Changed:
- The scheduler now takes into account the ground coverage of newly downloaded SLCs so that the download of an original SLC in e.g. France will not trigger AoIs in the Netherlands on the same track.
- Track `s1_asc_t117` (which overlaps with the AoI for about 9 square km near Simonswolde, Germany) is now excluded from the `be_lu_nl_benelux` AoI
- Track `s1_dsc_t110` (which overlaps with the AoI for about 12 square km in the Wadden Sea southeast of Schiermonnikoog) is now excluded from the `nl_groningen` and `nl_groningen_cubic` AoIs

## [v2.3.5](https://github.com/TUDelftGeodesy/caroline/tree/ff1906c0fe7a2a6c5c1b1446e38cc722b6e078c4) (22-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/52193011493b2681a7264a3a2be6f6458f940b59...ff1906c0fe7a2a6c5c1b1446e38cc722b6e078c4))

### Changed:
- `nl_groningen` now submits its portal layers to the `nl_groningen` portal instead of `nl_grijpskerk`

## [v2.3.4](https://github.com/TUDelftGeodesy/caroline/tree/52193011493b2681a7264a3a2be6f6458f940b59) (22-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/4ac2eec43afb2a3f99f293b036d360455e04f4b1...52193011493b2681a7264a3a2be6f6458f940b59))

### Added:
- Proper documentation on the [architecture](docs/architecture.md), a [glossary](docs/glossary.md), the [parameter files](docs/parameter-file.md), Caroline [management](docs/management.md)

### Fixed:
- `mrm` now reads the correct project ID again
- The [development](docs/development.md) now includes AoI management and documentation update references.

## [v2.3.3](https://github.com/TUDelftGeodesy/caroline/tree/4ac2eec43afb2a3f99f293b036d360455e04f4b1) (15-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/b1fca0f40ad5794540efba78d1fbd787a61bd665...4ac2eec43afb2a3f99f293b036d360455e04f4b1))

### Added:
- `bash-file-directory-is-reusable` key in [job-definitions.yaml](config/job-definitions.yaml), indicating whether or not consecutive runs can run in the same directory. If `False`, directories will be appended with a date to make the directory unique.

### Changed:
- `DePSI` now starts to run in a date-affixed directory so that runs cannot interfere with one another any more by moving the directory.
- `email` now has `"*"` as a requirement which will be interpreted as being a dependency to all other jobs.


## [v2.3.2](https://github.com/TUDelftGeodesy/caroline/tree/b1fca0f40ad5794540efba78d1fbd787a61bd665) (15-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/ce3446d783f4ff33703d94de39e7fd5bcd7b9035...b1fca0f40ad5794540efba78d1fbd787a61bd665))

### Changed:
- `nl_groningen_cubic` no longer runs `crop_to_zarr`

### Fixed:
- `nl_groningen_cubic` will now read the correct crop from `nl_groningen`


## [v2.3.1](https://github.com/TUDelftGeodesy/caroline/tree/ce3446d783f4ff33703d94de39e7fd5bcd7b9035) (14-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/826b716e2a7c26d8ce9858f2b567530a9e5161c8...ce3446d783f4ff33703d94de39e7fd5bcd7b9035))

### Fixed:
- `email` will now be dependent on `portal_upload` and `s1_download` to prevent the email sending before these jobs finish

## [v2.3.0](https://github.com/TUDelftGeodesy/caroline/tree/826b716e2a7c26d8ce9858f2b567530a9e5161c8) (12-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/f9f14bd19aab322adc28f1f552b2f8a59af23fba...826b716e2a7c26d8ce9858f2b567530a9e5161c8))

### Added:
- `s1_download` job
- Periodic downloads are now part of CAROLINE proper instead of its separate environment
- This changelog
- AoIs `be_lu_nl_benelux` and `is_iceland`
- area-track-lists are now directly generated, with controls to include or exclude specific tracks


### Changed:
- `nl_groningen_cubic` now runs on the same crop as `nl_groningen`
- Added the previous developers back in [README.md](README.md)
- Tracks now only trigger on new images of VV+VH polarisation that were acquired in the last 30 days, to prevent repeat triggering during the running of an `s1_download` job
- Whether or not an AoI is active is now specified in the parameter file

### Removed:
- Deprecated `download` directory, as it is replaced by the [caroline-download](https://github.com/TUDelftGeodesy/caroline-download) package
- Deprecated `config/area-track-lists` directory

## [v2.2.2](https://github.com/TUDelftGeodesy/caroline/tree/f9f14bd19aab322adc28f1f552b2f8a59af23fba) (07-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/ffe9e7556051f9432e95c5dc0ce0d2192805fed1...f9f14bd19aab322adc28f1f552b2f8a59af23fba))

### Fixed:
- `nl_groningen_cubic` now has its correct AoI


## [v2.2.1](https://github.com/TUDelftGeodesy/caroline/tree/ffe9e7556051f9432e95c5dc0ce0d2192805fed1) (06-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/baecc68bcbc73ba83861df7def9205d58adb3571...ffe9e7556051f9432e95c5dc0ce0d2192805fed1))

### Changed:
- If multiple reference points are present, all are specified in the output of `DePSI_post` instead of throwing an error

## [v2.2.0](https://github.com/TUDelftGeodesy/caroline/tree/baecc68bcbc73ba83861df7def9205d58adb3571) (06-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/aec43497e432aed5d7eb889bec93d1799ef9f5a9...baecc68bcbc73ba83861df7def9205d58adb3571))

### Added:
- Contextual data manager providing daily updates
- [Contextual data definitions](config/contextual-data-definitions.yaml)
- Designated Target Database as contextual data
- Contextual data updating during installation

### Changed:
- The default configuration file is now properly defined

## [v2.1.12](https://github.com/TUDelftGeodesy/caroline/tree/aec43497e432aed5d7eb889bec93d1799ef9f5a9) (01-May-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/c7108d9299147163ded560a6cd52473c8fed0979...aec43497e432aed5d7eb889bec93d1799ef9f5a9))

### Fixed:
- `crop-to-zarr` will now terminate if its workers have died

## [v2.1.11](https://github.com/TUDelftGeodesy/caroline/tree/c7108d9299147163ded560a6cd52473c8fed0979) (30-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/1182e39f1dd4c105568ce2a3b0224bb35a3ca4d1...c7108d9299147163ded560a6cd52473c8fed0979))

### Fixed:
- The correct index for Matlab checking in the proper finish check is now selected

## [v2.1.10](https://github.com/TUDelftGeodesy/caroline/tree/1182e39f1dd4c105568ce2a3b0224bb35a3ca4d1) (30-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/d727f159f9a9900d65cc96bdc42b91f94350597e...1182e39f1dd4c105568ce2a3b0224bb35a3ca4d1))

### Added:
- AoI `nl_groningen_cubic`

## [v2.1.9](https://github.com/TUDelftGeodesy/caroline/tree/d727f159f9a9900d65cc96bdc42b91f94350597e) (30-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/fb38928fd9a937b1a8b40f875909ff49270e130a...d727f159f9a9900d65cc96bdc42b91f94350597e))

### Fixed:
- Github plugins are now separated by branch or tag, as the commands to update both differ


## [v2.1.8](https://github.com/TUDelftGeodesy/caroline/tree/fb38928fd9a937b1a8b40f875909ff49270e130a) (29-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/fc67d3c4ef658470f3c9c22377d8168c22fff73c...fb38928fd9a937b1a8b40f875909ff49270e130a))

### Fixed:
- The directory contents file is now read properly during the proper job completion check

## [v2.1.7](https://github.com/TUDelftGeodesy/caroline/tree/fc67d3c4ef658470f3c9c22377d8168c22fff73c) (28-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/19d02c3e3ff81a2c467ce28bce0a25c625e921d4...fc67d3c4ef658470f3c9c22377d8168c22fff73c))

### Fixed:
- Generation of the directory contents now reads the correct configuration file

## [v2.1.6](https://github.com/TUDelftGeodesy/caroline/tree/19d02c3e3ff81a2c467ce28bce0a25c625e921d4) (28-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/e4cda48536bfebd6438cd3abdbaf05fdf5642808...19d02c3e3ff81a2c467ce28bce0a25c625e921d4))

### Changed:
- Emails are now managed from [job-definitions.yaml](config/job-definitions.yaml)
- The generation of the directory contents is now managed from [job-definitions.yaml](config/job-definitions.yaml)
- Proper job completion is now checked using `sacct`

### Fixed:
- Emails now have a sender and are no longer quarantined for 196 minutes

### Removed:
- Documentation of `write_run_file` is no longer specifies which configuration parameters are available

## [v2.1.5](https://github.com/TUDelftGeodesy/caroline/tree/e4cda48536bfebd6438cd3abdbaf05fdf5642808) (28-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/545e47956b06c66211ccdfa6ea92ead4927be457...e4cda48536bfebd6438cd3abdbaf05fdf5642808))

### Changed:
- The check on whether a job should be scheduled or not is now a function

## [v2.1.4](https://github.com/TUDelftGeodesy/caroline/tree/545e47956b06c66211ccdfa6ea92ead4927be457) (23-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/224921ebfbe3777455ee8eb419f5ca7ab38663bc...545e47956b06c66211ccdfa6ea92ead4927be457))

### Fixed:
- The scheduler now properly handled dependencies across different AoIs if the specified dependencies are formatted as a list

## [v2.1.3](https://github.com/TUDelftGeodesy/caroline/tree/224921ebfbe3777455ee8eb419f5ca7ab38663bc) (22-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/3611a19fe2fecc666d1d2aa43d00a511750bb8db...224921ebfbe3777455ee8eb419f5ca7ab38663bc))

### Changed:
- `crop` is now named `crop-to-raw`
- `re-SLC` is now named `crop-to-zarr`

## [v2.1.2](https://github.com/TUDelftGeodesy/caroline/tree/3611a19fe2fecc666d1d2aa43d00a511750bb8db) (22-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/1907171f50b21e6cd2168e64ebeb2367379069e1...3611a19fe2fecc666d1d2aa43d00a511750bb8db))

### Changed:
- PSP setting for `DePSI`, `nl_groningen`

## [v2.1.1](https://github.com/TUDelftGeodesy/caroline/tree/1907171f50b21e6cd2168e64ebeb2367379069e1) (17-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/d0c32d613f42dcdd63bf1365dbb010ec47ccc3f4...1907171f50b21e6cd2168e64ebeb2367379069e1))

### Added:
- The virtual environment is now created if it does not yet exist
- Explanation for how to use a local test configuration

### Removed:
- Explanation on how to make a virtual environment

## [v2.1.0](https://github.com/TUDelftGeodesy/caroline/tree/d0c32d613f42dcdd63bf1365dbb010ec47ccc3f4) (17-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/2821ba5983dcd2fca1e706520d7de7eb01f8ea6e...d0c32d613f42dcdd63bf1365dbb010ec47ccc3f4))

### Added:
- Testing environment specifications in [spider-test-config.yaml](config/spider-test-config.yaml)  
- Instructions on installing the test environment
- Filter possibility to only run jobs on AoIs where settings in the parameter file are as specified
- The configuration is now added as `installation-config.yaml` in [config](config) during the installation
- `TEST` run mode, which will not trigger `find-new-insar-files.sh`

### Changed:
- The path configuration is now read from [spider-config.yaml](config/spider-config.yaml) 
- The job configurations are now read from [job-definitions.yaml](config/job-definitions.yaml)
- The plugins are now read from [plugin-definitions.yaml](config/plugin-definitions.yaml)
- `SENDMAIL_DIRECTORY` is now named `SENDMAIL_EXECUTABLE`
- The specified dependencies are all added as dependencies to the job submission, and are filtered based on what is actually submitted
- Move plugin-related dependencies to an optional `plugins` dependency package


## [v2.0.13](https://github.com/TUDelftGeodesy/caroline/tree/2821ba5983dcd2fca1e706520d7de7eb01f8ea6e) (15-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/a1cb07fd4e7bb3637c7bf90016ec3422213386cb...2821ba5983dcd2fca1e706520d7de7eb01f8ea6e))

### Fixed:
- Formatting of the logging email used to split the logs at the wrong location

## [v2.0.12](https://github.com/TUDelftGeodesy/caroline/tree/a1cb07fd4e7bb3637c7bf90016ec3422213386cb) (15-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/4939c3b806318de8c276a6ede06ed8bcef5e903d...a1cb07fd4e7bb3637c7bf90016ec3422213386cb))

### Added:
- Definitions for `plugin` and `patch` in [README.md](README.md)
- The [development guide](docs/development.md)

### Changed:
- Processing parameters of `nl_limburg` to ease the detection of the IGRS


## [v2.0.11](https://github.com/TUDelftGeodesy/caroline/tree/4939c3b806318de8c276a6ede06ed8bcef5e903d) (14-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/e46ca07fcde22d6bf6016cb6efe776b3685a7544...4939c3b806318de8c276a6ede06ed8bcef5e903d))

### Fixed:
- f-strings do not exist in Python 2, and are now no longer used in `DeInSAR`

## [v2.0.10](https://github.com/TUDelftGeodesy/caroline/tree/e46ca07fcde22d6bf6016cb6efe776b3685a7544) (14-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/ec0aaf58798fcdb092eb6f6585099083412f7c8e...e46ca07fcde22d6bf6016cb6efe776b3685a7544))

### Fixed:
- `DeInSAR` now reads the coregistration directory instead of the crop directory

## [v2.0.9](https://github.com/TUDelftGeodesy/caroline/tree/ec0aaf58798fcdb092eb6f6585099083412f7c8e) (14-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/3fe89d2b26446a6e69508e7c1ee02a6d9606dea7...ec0aaf58798fcdb092eb6f6585099083412f7c8e))

### Fixed:
- `DeInSAR` now uses the correct Python version (Python 2.7 instead of Python 3.10)

## [v2.0.8](https://github.com/TUDelftGeodesy/caroline/tree/3fe89d2b26446a6e69508e7c1ee02a6d9606dea7) (14-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/ba0f1a2eb0cf23988d4260d30a334e1e737ff69e...3fe89d2b26446a6e69508e7c1ee02a6d9606dea7))

### Fixed:
- `DeInSAR` now uses the correct keyword when reading the shapefile extent

## [v2.0.7](https://github.com/TUDelftGeodesy/caroline/tree/ba0f1a2eb0cf23988d4260d30a334e1e737ff69e) (14-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/08200f6569ba2c051ffefe05ec06f458f6071108...ba0f1a2eb0cf23988d4260d30a334e1e737ff69e))

### Changed:
- Coregistration of `nl_north_holland_south_tsx` now runs on `infinite` partition

## [v2.0.6](https://github.com/TUDelftGeodesy/caroline/tree/08200f6569ba2c051ffefe05ec06f458f6071108) (14-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/c8158ac89e361896d4b06c349523d77f1b0703a1...08200f6569ba2c051ffefe05ec06f458f6071108))


### Fixed:
- Detection of the mother image for non-Sentinel-1 in `crop` now works regardless of `DeInSAR` version




## [v2.0.5](https://github.com/TUDelftGeodesy/caroline/tree/c8158ac89e361896d4b06c349523d77f1b0703a1) (10-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/083892b999d3bf4a0cc4612e6e60a5bf058b6725...c8158ac89e361896d4b06c349523d77f1b0703a1))

### Added
- Definition of `workflow` to [README.md](README.md)

### Fixed:
- Formatting of portal upload flags now registers newlines
- Abbreviation of `nl_veenweiden` in [abbreviations.md](docs/abbreviations.md) is now correct



## [v2.0.4](https://github.com/TUDelftGeodesy/caroline/tree/083892b999d3bf4a0cc4612e6e60a5bf058b6725) (10-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/81d4a08f7fe0671118730d5e112349f25126f2cd...083892b999d3bf4a0cc4612e6e60a5bf058b6725))

### Added
- AoI `nl_marken_tsx`

### Changed:
- `nl_groningen` now also runs `DePSI` and `DePSI_post`
- `nl_limburg` now also runs `Doris v5`

### Removed:
- AoIs `nl_groningen_depsi` and `nl_limburg_stack`

## [v2.0.3](https://github.com/TUDelftGeodesy/caroline/tree/81d4a08f7fe0671118730d5e112349f25126f2cd) (10-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/07ef9b308b0aba75f66f5c9334ed2f4ed3c430d1...81d4a08f7fe0671118730d5e112349f25126f2cd))


### Fixed:
- Finished portal upload no longer logs as `initiated`



## [v2.0.2](https://github.com/TUDelftGeodesy/caroline/tree/07ef9b308b0aba75f66f5c9334ed2f4ed3c430d1) (10-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/aba18dc3205b65f6b00664493cf46f6f2df238f3...07ef9b308b0aba75f66f5c9334ed2f4ed3c430d1))


### Fixed:
- Faulty path that caused log email to not send is corrected

## [v2.0.1](https://github.com/TUDelftGeodesy/caroline/tree/aba18dc3205b65f6b00664493cf46f6f2df238f3) (09-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/69d07113ce479922d623604e3866544bf17d4038...aba18dc3205b65f6b00664493cf46f6f2df238f3))


### Fixed:
- Email generation will only attempt to read the directory contents when the SLURM output exists



## [v2.0.0](https://github.com/TUDelftGeodesy/caroline/tree/69d07113ce479922d623604e3866544bf17d4038) (08-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/c141134e837314b9d38aa5778add312d6b0b0a4d...69d07113ce479922d623604e3866544bf17d4038))

### Added:
- Terminology definitions `module`, `submodule`, `job`, `function`
- Installation explanation
- Central configuration of paths
- Inline and function documentation
- Jobs are now submitted as dependencies to one another instead of with a `CAROLINE` manager
- Abbreviations for jobs and AoIs to show up in the `squeue`
- Abbreviation documentation in [abbreviations.md](docs/abbreviations.md)
- Plugin patches are now included in the repository
- Ability to specify partitions for some jobs

### Changed:
- All functionality is moved from the prototype directory into [caroline](caroline), and split over the respective Python functions
- All jobs are now run using [start_job.sh](scripts/start_job.sh), using one function from [preparation.py](caroline/preparation.py) and optionally one bash file generated from [templates](templates)
- The scheduler is now fully Python-implemented 
- The installation on Spider is now Python-based
- The CAROLINE virtual environment is automatically updated during installation
- area-track-lists and parameter files are now stored in [config](config)
- Plugins are now installed in a central `caroline-plugins` location from the central configuration
- All bash scripts and other modular scripts are centralized in [scripts](scripts)
- The portal upload is split off from `run-caroline.sh` and now checks ever hour
- Crontab example now includes all necessary bash files
- Parameters to be replaced in templates are now indicated by `**parameter**` instead of `{parameter}`

### Fixed:
- Debug folders are now ignored
- [README.md](README.md) reflects the current state of the repository 
- Contents of `caroline` folder are now ruff-compliant
- KML generation code is now more understandable
- Template for `DeInSAR.py` is now human-readable
- Template for `re-SLC.py` is now human-readable

### Deprecated:
- Airflow management
- Download management using Airflow
- Interferogram processing using Airflow

### Removed:
- Prototype directory
- CAROLINE manager scripts
- CAROLINE version from parameter file names and variables
- Deprecated setup configuration from [setup.py](setup.py)


## [v1.0.0](https://github.com/TUDelftGeodesy/caroline/tree/c141134e837314b9d38aa5778add312d6b0b0a4d) (01-Apr-2025, [diff](https://github.com/TUDelftGeodesy/caroline/compare/4b8492b1dfa424735f65cf38b717c89501c76996...c141134e837314b9d38aa5778add312d6b0b0a4d))

### Added:
- Ruff workflow on pull request
- Ruff workflow on pre-commit hook
- AoI dependencies
- AoIs `id_jakarta_large`, `id_jakarta`, `id_jakarta_cubic`, `gr_santorini`, `nl_woerden`, `nl_amsterdam`, `nl_amsterdam_extended`, `nl_amsterdam_tsx`, `nl_assendelft`, `nl_grijpskerk`, `nl_groningen`, `nl_groningen_depsi`, `nl_limburg`, `nl_limburg_stack`, `nl_nieuwolda`, `nl_north_holland_south_tsx`, `nl_schoonebeek`, `nl_veenweiden`, `nl_zegveld`, `sg_singapore`
- Daily generating AoI extent overview kml containing AoIs, coregistered stacks, and downloaded SLCs
- Daily log email
- Ability to force-start AoIs
- Ability to upload portal layers to different Skygeo customers (instead of only `caroline`)
- Warning emails to the admins if portal layer upload fails due to `ssh` keys missing
- Send emails upon completion of a job
- Logging of all jobs to a central log
- Bash file `summarize-running-jobs.sh` to get information on all running jobs
- Job `crop` as a more stable replacement for `Stack stitching`
- Job `DeInSAR` for non-Sentinel-1 coregistration
- Support for other sensors in `crop`, `DePSI`
- Reference point modes `independent`, `constant`, and `hardcoded` in `DePSI`
- Job `Re-SLC` to generate zarr-stacks
- Single-polarisation images are now supported in the incomplete download filter
- Detection of which jobs completed correctly and which did not
- Test script running on `short` partition to allow testing before pushing live
- Project owner, engineer, objective and notes

### Changed:
- Upload portal layers from the login node instead of from the compute node due to firewall issues
- Send emails using `sendmail` instead of `mailx`
- Reflect changed OS in recompiled C code for Gdal environment
- Add upload date to portal layers to avoid name clashes
- Sort the Python files into `OLD`, `generate`, `setup`, and `wait`
- Parameter files are now read into a dictionary instead of a list
- DEMs are now managed from the parameter file to allow non-Netherlands AoIs

### Fixed:
- CAROLINE is installable from `pyproject.toml`
- Align DEM of the Netherlands properly
- Multi-track starts will no longer crash in `DePSI` generation if earlier steps crashed
- Downloads are now detected using `json` files instead of the no longer provided `xml` files
- Installs are blocked when `re-SLC` or `crop` is running to avoid those jobs crashing
- Add plugin patches to `ps_calibration.m` and `get_stack_parameters.m` (`DePSI`), and `ps_post_write_shape_csv.m` (`DePSI_post`)
- Code is no longer run in the Software directory but rather in a separate `run` directory

### Removed:
- `Stack stitching` job (replaced by `crop`)

## [v0.2.0](https://github.com/TUDelftGeodesy/caroline/tree/4b8492b1dfa424735f65cf38b717c89501c76996) (14-Apr-2023, [diff](https://github.com/TUDelftGeodesy/caroline/compare/afd68b0489cee6f70e73485a1b815d6a8bb5e932...4b8492b1dfa424735f65cf38b717c89501c76996))

### Added:
- Wrapper to run from cron
- Detection when new image is downloaded
- Area-track-lists to trigger AoIs when new images are downloaded
- Upload possibility to SkyGeo viewers under `caroline` user
- `README` for `Stack stitching`
- Custom shapefile support
- Support for `CAROLINE` environment variable
- Track support in `CAROLINE.sh`
- Config file support in `CAROLINE.sh`
- Installation script on `Spider`
- Possibility to add patches to plugins
- Patch to `ps_read_process_directory` in `DePSI`
- AoI `nl_amsterdam` 

### Changed
- CAROLINE now supports `SLURM`-managed HPCs instead of `Torque`-managed HPCs
- `Stack stitching` output is now stored in `cropped_stack` instead of `<AoI_name>_cropped_stack`
- `Stack stitching` output files no longer have the `AoI_name` in the name
- `cpxfiddle` is treated as a plugin instead of an always available command
- `DePSI`, `RDNAPtrans`, `Geocoding` and `DePSI_post` now have mutable paths
- `DePSI_post` plugin is updated to 2.1.4.0
- `DePSI_post` parameters are added to the parameter file
- `Matlab` supported version is changed from `R2020a` to `R2021b`
- `Stack stitching` now runs on 2 cpus instead of 1
- DEMs are now specified from the parameter file
- Previous `DePSI` results are moved to a date-annotated folder instead of overwritten

### Fixed
- `Tarball` mode in `DePSI_post` will no longer also create `csv` output
- `Stack stitching` scripts are cleaned from excess code
- Always include the `mother` image in the `Doris v5` stack generation
- Proper detection of `h2ph` files in `Stack stitching`
- `job_id` files for `DePSI-post` and `mrm` are now stored in the `psi` directory instead of the base `DePSI` directory
- Incomplete downloads are removed properly in a second run

### Removed
- Excess files in `Stack stitching`
- Broken soft links

## [v0.1.0](https://github.com/TUDelftGeodesy/caroline/tree/afd68b0489cee6f70e73485a1b815d6a8bb5e932) (16-Aug-2022)

### Added:

- `Doris v5` job
- `Stack stitching` job
- `DePSI` v2.2.1.1 job
- `DePSI_post` v2.1.2.0 job
- Tarball job
- Support for running on a `Queue Submission`-managed HPC
- Rectangular AoI support
- CAROLINE manager script
- Initial download support via DAG
- Initial Airflow workflows via DAG
- Interferogram generation via DAG
