<!-- markdownlint-configure-file { "MD024": { "siblings_only": true } } -->

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Remove unused `toml` dev dependency <https://github.com/gtronset/beets-filetote/pull/452>

## [1.4.0] - 2026-12-10

### Changed

- Support beets v2.15 <https://github.com/gtronset/beets-filetote/pull/446>
- Support Python 3.15 and drop Python 3.10 (beets v2.15 requires Python 3.11.5+)
  <https://github.com/gtronset/beets-filetote/pull/447>
- Update CI runners from Ubuntu 24.04 to 26.04
  <https://github.com/gtronset/beets-filetote/pull/448>

### Fixed

- Run tox environments on their intended Python version (not the `.python-version` pin)
  and update pinned Python versions to their latest patches
  <https://github.com/gtronset/beets-filetote/pull/449>
- Improve installation documentation and fix misleading error message relating to `patterns`
  <https://github.com/gtronset/beets-filetote/pull/450>

## [1.3.9] - 2026-12-09

### Changed

- Bump dependencies <https://github.com/gtronset/beets-filetote/pull/438>
    - beets (locked, dev) from 2.13.1 to 2.14.1
    - mypy from 2.3.0 to 2.4.1
    - ruff from 0.16.1 to 0.17.6
    - semgrep from 1.171.0 to 1.189.0
    - typeguard from 4.5.2 to 4.7.0
    - uv-build requirement from <0.12 to <0.14
    - pre-commit: markdownlint-cli2 v0.24.0, pyupgrade v3.22.0, typos v1.51.1,
      validate-pyproject v0.27
    - actions/attest 4.2.2, actions/checkout 7.0.1, actions/download-artifact 8.0.2,
      actions/setup-python 7.1.0, actions/upload-artifact 7.0.2,
      astral-sh/setup-uv 10.3.2, crate-ci/typos 1.51.1,
      DavidAnson/markdownlint-cli2-action 24.2.0, pypa/gh-action-pypi-publish 1.14.3
    - Refresh remaining locked dependencies
- Use per-job uv caches in CI <https://github.com/gtronset/beets-filetote/pull/438>
- Fix Dependabot pre-commit groupings and group minor/patch updates
  <https://github.com/gtronset/beets-filetote/pull/439>
- Bump astral-sh/setup-uv from 10.3.2 to 10.4.2 in the github-actions group <https://github.com/gtronset/beets-filetote/pull/441>
- Bump the "typos" group with 2 updates across multiple ecosystems <https://github.com/gtronset/beets-filetote/pull/443>
- Group markdownlint-cli2 GH action & pre-commit hook in Dependabot and bump to
  v25.1.0 / v0.24.2 <https://github.com/gtronset/beets-filetote/pull/445>

## [1.3.8] - 2026-12-09

### Changed

- Align type helpers and test fixtures with beets v2.13 APIs by @treyturner
  <https://github.com/gtronset/beets-filetote/pull/373>
- Support beets v2.14 by running CLI tests through beets' command handlers by
  @treyturner <https://github.com/gtronset/beets-filetote/pull/436>

## [1.3.7] - 2026-08-04

### Changed

- Modernize `pyproject` license for PEP 639 <https://github.com/gtronset/beets-filetote/pull/327>
- Bump ruff from 0.15.17 to 0.15.18 <https://github.com/gtronset/beets-filetote/pull/333>
- Bump pytest from 9.0.3 to 9.1.1 <https://github.com/gtronset/beets-filetote/pull/332>
- Bump actions/checkout from 6.0.3 to 7.0.0 <https://github.com/gtronset/beets-filetote/pull/329>
- Bump <https://github.com/igorshubovych/markdownlint-cli> from v0.48.0 to 0.49.0 <https://github.com/gtronset/beets-filetote/pull/330>
- Bump DavidAnson/markdownlint-cli2-action from 23.2.0 to 24.0.0 and use in precommit <https://github.com/gtronset/beets-filetote/pull/343>
- Bump mypy from v2.1.0 to 2.2.0 <https://github.com/gtronset/beets-filetote/pull/346>
- Bump beets from 2.11.0 to 2.12.0 <https://github.com/gtronset/beets-filetote/pull/340>
- Bump ruff from 0.15.18 to 0.15.21 <https://github.com/gtronset/beets-filetote/pull/348>
- Use multi-ecosystem-group with Dependabot <https://github.com/gtronset/beets-filetote/pull/352>
- Add Windows to beets `master` test & update to `windows-2025` <https://github.com/gtronset/beets-filetote/pull/353>
- Only run beets `master` tests on schedule and manually <https://github.com/gtronset/beets-filetote/pull/354>
- Add beets `master`-specific mypy check <https://github.com/gtronset/beets-filetote/pull/369>
- Bump ruff group from v0.15.21 to 0.16.1 & change import styling to be more ruff
  idiomatic (from isort) <https://github.com/gtronset/beets-filetote/pull/367>
- Bump the "mypy" group with 1 update across multiple ecosystems <https://github.com/gtronset/beets-filetote/pull/360>
- Fix `sorted_walk` and `DefaultTemplateFunctions` compatibility with beets `master` by
  @arogl <https://github.com/gtronset/beets-filetote/pull/351>
- Polish fixes for beets v2.13 and allow `%aunique{}` <https://github.com/gtronset/beets-filetote/pull/370>
- Fix tox ENV list to include `beets-2_13` <https://github.com/gtronset/beets-filetote/pull/372>

### Fixed

- Bugfix: Use placeholders and args for logging <https://github.com/gtronset/beets-filetote/pull/335>
- Support Beets 2.12 (LegacyFormatter) & fix tests against Beets `master` <https://github.com/gtronset/beets-filetote/pull/336>

## [1.3.6] - 2026-06-17

### Added

- Increase `info` and `debug` logging for user troubleshooting <https://github.com/gtronset/beets-filetote/pull/320>

### Fixed

- Fix `exclude` config loading to correctly load and validate <https://github.com/gtronset/beets-filetote/pull/316>
- Remove vestigial CI/Dev-related FFmpeg installs <https://github.com/gtronset/beets-filetote/pull/321>

### Changed

- Migrate test suite from `unittest` to `pytest`-native fixtures <https://github.com/gtronset/beets-filetote/pull/275>
- Remove legacy package files: drop beetsplug `__init__.py` and `setup.py` <https://github.com/gtronset/beets-filetote/pull/315>
- Pin Dev and CI related resources to SHA tags & Improve Dependabot Settings <https://github.com/gtronset/beets-filetote/pull/317>
- Migrate project tooling from Poetry to `uv` <https://github.com/gtronset/beets-filetote/pull/322>
- Bump ruff from 0.15.16 to 0.15.17 <https://github.com/gtronset/beets-filetote/pull/324>
- Improve release security and add attestation <https://github.com/gtronset/beets-filetote/pull/325>

## [1.3.5] - 2026-06-08

### Added

- Add `pipx` installation instructions <https://github.com/gtronset/beets-filetote/pull/307>

### Changed

- Bump crate-ci/typos from 1.45.1 to 1.47.2 <https://github.com/gtronset/beets-filetote/pull/304>
- Bump ruff from 0.15.11 to 0.15.16 <https://github.com/gtronset/beets-filetote/pull/305>
- Bump llvmlite from 0.45.1 to 0.47.0 <https://github.com/gtronset/beets-filetote/pull/288>
- Remove explicit `llvmlite` dependency group <https://github.com/gtronset/beets-filetote/pull/306>
- Update `mypy`, `pytest`, and `precommit` <https://github.com/gtronset/beets-filetote/pull/308>
- Support Python 3.14 & run CI tests for Beets 2.10 & 2.11 <https://github.com/gtronset/beets-filetote/pull/310>
- Recommend/use `prek` over `pre-commit` <https://github.com/gtronset/beets-filetote/pull/311>

### Fixed

- Support Beets 2.11 multidisc importer pattern constants <https://github.com/gtronset/beets-filetote/pull/303>
- Import `get_path_formats` from its new location in `beets.util.pathformats` <https://github.com/gtronset/beets-filetote/pull/302>

## [1.3.4] - 2026-04-17

- Remove upper version bound and support Beets 2.8 & 2.9 <https://github.com/gtronset/beets-filetote/pull/284>

## [1.3.3] - 2026-03-11

### Changed

- Support Beets ~2.7 <https://github.com/gtronset/beets-filetote/pull/277>

## [1.3.2] - 2026-03-06

### Fixed

- Vendor DummyIO as a temporary stopgap <https://github.com/gtronset/beets-filetote/pull/272>

### Added

- Add `duplicate_action` to configure how Filetote handles artifact conflicts <https://github.com/gtronset/beets-filetote/pull/264>

### Changed

- Use `pathlib.Path` instead of `os.path` <https://github.com/gtronset/beets-filetote/pull/255>
- Bump crate-ci/typos and fix misc. typos/grammar <https://github.com/gtronset/beets-filetote/pull/260>
- Don't emit "skipping artifact" logs if artifact is being moved to same as source <https://github.com/gtronset/beets-filetote/pull/262>
- Smarter multi-disc handling and album path detection <https://github.com/gtronset/beets-filetote/pull/265>
- Bump Dependencies (ruff, typos, etc.) & Fix new Ruff findings <https://github.com/gtronset/beets-filetote/pull/273>

## [1.3.1] - 2026-02-07

### Fixed

- Fix beets Versions and Move `llvmlite` to Dep Group <https://github.com/gtronset/beets-filetote/pull/257>

## [1.3.0] - 2026-02-05

### Changed

- Update Filetote to allow for beets 2.6; Drop support for beets 2.3 and Python 3.9 <https://github.com/gtronset/beets-filetote/pull/253>

## [1.2.0] - 2026-02-05

### Changed

- Run Pytest in Parallel <https://github.com/gtronset/beets-filetote/pull/237>
- Use `numpy` >v2.1 for Py313+ <https://github.com/gtronset/beets-filetote/pull/238>
- Refactor and improve Filetote functions, improve test suites loading, and misc. bug
  fixes <https://github.com/gtronset/beets-filetote/pull/249>
- Upgrade pre-commit hooks & packages (Ruff, Typos, etc.) <https://github.com/gtronset/beets-filetote/pull/251>

## [1.1.1] - 2025-12-15

### Fixed

- Improve Hardlink, Reflink, and Symlink probing in Tests <https://github.com/gtronset/beets-filetote/pull/223>
- Update Filetote to allow for newer beets versions (2.4 & 2.5) and improve testing <https://github.com/gtronset/beets-filetote/pull/231>
- Update pre-commit & CHANGELOG <https://github.com/gtronset/beets-filetote/pull/235>
- Update Dependencies:
    - Bump actions/checkout from 5 to 6 <https://github.com/gtronset/beets-filetote/pull/225>
    - Bump crate-ci/typos from 1.36.3 to 1.40.0 <https://github.com/gtronset/beets-filetote/pull/228>
    - Bump peter-evans/create-pull-request from 7 to 8 <https://github.com/gtronset/beets-filetote/pull/232>
    - Bump DavidAnson/markdownlint-cli2-action from 20 to 22 <https://github.com/gtronset/beets-filetote/pull/233>
    - Bump actions/cache from 4 to 5 <https://github.com/gtronset/beets-filetote/pull/234>

## [1.1.0] - 2025-09-28

### Changed

- Update Filetote to work with beets v2.3.0 <https://github.com/gtronset/beets-filetote/pull/213>

## Fixed

- Fix Readme CI URLs for new Workflow name <https://github.com/gtronset/beets-filetote/pull/196>

## [1.0.3] - 2025-05-19

### Changed

- Explicitly set `permissions` on all Workflows <https://github.com/gtronset/beets-filetote/pull/187>
- Add better Workflow caching & other CI performance tweaks <https://github.com/gtronset/beets-filetote/pull/191>
- Switch to using `pre-commit-update` instead of `pre-commit autoupdate` <https://github.com/gtronset/beets-filetote/pull/193>
- Use Poetry to manage Tox dependencies <https://github.com/gtronset/beets-filetote/pull/194>

### Fixed

- Handle `convert` temp file locations overriding `Item.path` <https://github.com/gtronset/beets-filetote/pull/188>
- Fix CHANGELOG (duplicate heading) <https://github.com/gtronset/beets-filetote/pull/189>

## [1.0.2] - 2025-05-14

### Changed

- Improve the `exclude` setting to allow filenames, extensions, and patterns <https://github.com/gtronset/beets-filetote/pull/179>
- Update `ruff` to `0.11.9` <https://github.com/gtronset/beets-filetote/pull/183>
- Provide `filetote:default` to configure custom default renaming for otherwise
  unspecified artifacts <https://github.com/gtronset/beets-filetote/pull/181>
- Import `annotations` and improve typing for py38+ <https://github.com/gtronset/beets-filetote/pull/184>

### Fixed

- Bugfix: allow list of strings for deprecated `exclude` config <https://github.com/gtronset/beets-filetote/pull/180>
- Update Pre-commit Updated permissions to allow write <https://github.com/gtronset/beets-filetote/pull/182>
- Add tests to ensure priority and order for `paths` queries <https://github.com/gtronset/beets-filetote/pull/185>

## [1.0.1] - 2025-05-08

### Changed

- Update Readme to fix link <https://github.com/gtronset/beets-filetote/pull/168>
- Migrate to Ruff for Code Formatting and Linting <https://github.com/gtronset/beets-filetote/pull/174>
- Move tox config to pyproject.toml & add CONTRIBUTING <https://github.com/gtronset/beets-filetote/pull/175>
- Allow contents write permission in release workflow <https://github.com/gtronset/beets-filetote/pull/176>

### Fixed

- Bugfix: Apply `replace` settings when renaming artifacts <https://github.com/gtronset/beets-filetote/pull/177>

## [1.0.0] - 2025-05-06

### Changed

- Update Black version to fix vulnerability <https://github.com/gtronset/beets-filetote/pull/157>
- Update Filetote to support beets >=2.0.0 (and various cleanups) <https://github.com/gtronset/beets-filetote/pull/167>

## [0.4.9] - 2024-04-20

### Changed

- Update beets version & other dependency requirements <https://github.com/gtronset/beets-filetote/pull/155>

## [0.4.8] - 2024-01-03

### Added

- Add Security policy <https://github.com/gtronset/beets-filetote/pull/140>
- Allow for retaining path hierarchy <https://github.com/gtronset/beets-filetote/pull/144>

### Changed

- Test and ensure subdirectory with $albumpath <https://github.com/gtronset/beets-filetote/pull/141>
- Remove need for typing_extensions in plugin <https://github.com/gtronset/beets-filetote/pull/146>

## [0.4.7] - 2023-12-17

### Added

- Add tests to ensure inline plugin works <https://github.com/gtronset/beets-filetote/pull/130>
- Bugfix for Update CLI command <https://github.com/gtronset/beets-filetote/pull/133>

### Changed

- Improve README, Dev setup, & update mediafile for newer Py versions <https://github.com/gtronset/beets-filetote/pull/134>
- Various dependency updates

## [0.4.6] - 2023-12-03

### Fixed

- Fix reimport via query (IndexError bugfix) <https://github.com/gtronset/beets-filetote/pull/126>
- Refactor and Fix Pruning <https://github.com/gtronset/beets-filetote/pull/128>

## [0.4.5] - 2023-12-01

### Added

- Enable Filetote on "move" command <https://github.com/gtronset/beets-filetote/pull/124>

## [0.4.4] - 2023-11-23

### Fixed

- Reevaluate & fix types (now with stubs!) <https://github.com/gtronset/beets-filetote/pull/119>

## [0.4.3] - 2023-10-05

### Fixed

- Fix "cannot find the file specified" bug <https://github.com/gtronset/beets-filetote/pull/115>

### Changed

- Add support for Python 3.12 (py312) <https://github.com/gtronset/beets-filetote/pull/114>
- Various dependency updates

## [0.4.2] - 2023-05-19

### Changed

- Loosen Python version in Dockerfile <https://github.com/gtronset/beets-filetote/pull/92>
- Use the formatted version of Item fields <https://github.com/gtronset/beets-filetote/pull/93>

## [0.4.1] - 2023-05-15

### Changed

- Refactor fields to allow beets Item values <https://github.com/gtronset/beets-filetote/pull/90>

## [0.4.0] - 2023-05-14

### Added

- Add tox command for doing black changes <https://github.com/gtronset/beets-filetote/pull/48>
- Add mypy <https://github.com/gtronset/beets-filetote/pull/49>
- Allow paired files to be by ext <https://github.com/gtronset/beets-filetote/pull/54>
- Add flake8-bugbear & fix errors <https://github.com/gtronset/beets-filetote/pull/55>
- Add pattern match and alternative path format config section <https://github.com/gtronset/beets-filetote/pull/62>

### Changed

- Misc. Refactors to Filetote <https://github.com/gtronset/beets-filetote/pull/51>
- Test Suite Refactoring <https://github.com/gtronset/beets-filetote/pull/57>
- Add additional, stricter mypy settings <https://github.com/gtronset/beets-filetote/pull/59>
- Add testing for nested directories / multi-disc imports <https://github.com/gtronset/beets-filetote/pull/60>
- Various dependency updates

## [0.3.3] - 2023-01-08

### Fixed

- Bugfix of mediafile types - Exclude m4a, m4b, etc. <https://github.com/gtronset/beets-filetote/pull/43>

### Changed

- Add Release Action to CI in <https://github.com/gtronset/beets-filetote/pull/40>
- Only test py11 on Ubuntu in <https://github.com/gtronset/beets-filetote/pull/41>

## [0.3.2] - 2022-12-30

### Fixed

- MoveOperation bugfix for CLI overrides <https://github.com/gtronset/beets-filetote/pull/36>

## [0.3.1] - 2022-12-26

### Added

- Add Flake8 <https://github.com/gtronset/beets-filetote/pull/26>
- Add Pylint <https://github.com/gtronset/beets-filetote/pull/27>
- Auto-update pre-commit hooks <https://github.com/gtronset/beets-filetote/pull/29>
- Add Poetry <https://github.com/gtronset/beets-filetote/pull/31>

### Changed

- Rename `master` branch to `main` <https://github.com/gtronset/beets-filetote/pull/25>

## [0.3.0] - 2022-12-21

### Added

- CHANGELOG <https://github.com/gtronset/beets-filetote/pull/24>

### Changed

- Fix py3.6 CI issue & ignore py3.11 Win fails by @gtronset in <https://github.com/gtronset/beets-filetote/pull/22>
- Bump DavidAnson/markdownlint-cli2-action from 7 to 8 by @dependabot in <https://github.com/gtronset/beets-filetote/pull/20>
- Bump python from 3.11.0-alpine to 3.11.1-alpine by @dependabot in <https://github.com/gtronset/beets-filetote/pull/21>
- Rename plugin to Filetote by @gtronset in <https://github.com/gtronset/beets-filetote/pull/23>

## [0.2.2] - 2022-11-10

### Added

- Introduce "paired" file copies by @gtronset in <https://github.com/gtronset/beets-filetote/pull/15>
- Introduce reflinks, hardlinks, and symlinks by @gtronset in <https://github.com/gtronset/beets-filetote/pull/19>

### Changed

- Small update to specifying namespace by @gtronset in <https://github.com/gtronset/beets-filetote/pull/16>
- Add tests for renaming illegal chars by @gtronset in <https://github.com/gtronset/beets-filetote/pull/17>

## [0.2.1] - 2022-11-01

### Added

- Add "filenames" and "exclude" options by @gtronset in <https://github.com/gtronset/beets-filetote/pull/9>
- Improve path/renaming options by @gtronset in <https://github.com/gtronset/beets-filetote/pull/10>

### Changed

- Smarter file renaming with `filename:` path query prioritized by @gtronset in <https://github.com/gtronset/beets-filetote/pull/11>
- Pruning and test improvements by @gtronset in <https://github.com/gtronset/beets-filetote/pull/14>
- Lock mediafile requirement to ==0.10.0 by @dependabot in <https://github.com/gtronset/beets-filetote/pull/13>
- Bump python from 3.10-alpine to 3.11.0-alpine by @dependabot in <https://github.com/gtronset/beets-filetote/pull/12>

## [0.2.0] - 2022-10-21

### Added

- Rename and modernize multiple files by @gtronset in <https://github.com/gtronset/beets-filetote/pull/1>
- Bump requests from 2.22.0 to 2.28.1 by @dependabot in <https://github.com/gtronset/beets-filetote/pull/2>
- Bump mock from 2.0.0 to 4.0.3 by @dependabot in <https://github.com/gtronset/beets-filetote/pull/3>
- Fix LICENSE and cleanup README by @gtronset in <https://github.com/gtronset/beets-filetote/pull/4>
- Add pre-commit, black, isort, updates to setup.cfg by @gtronset in <https://github.com/gtronset/beets-filetote/pull/5>
- Add typo and MD Checks by @gtronset in <https://github.com/gtronset/beets-filetote/pull/6>
- Update compose to stay-alive by @gtronset in <https://github.com/gtronset/beets-filetote/pull/8>

### Updated

- Hard Fork from <https://github.com/adammillerio/beets-copyartifacts>

<!-- Release Links -->

[unreleased]: https://github.com/gtronset/beets-filetote/compare/v1.4.0...HEAD
[1.4.0]: https://github.com/gtronset/beets-filetote/releases/tag/v1.4.0
[1.3.9]: https://github.com/gtronset/beets-filetote/releases/tag/v1.3.9
[1.3.8]: https://github.com/gtronset/beets-filetote/releases/tag/v1.3.8
[1.3.7]: https://github.com/gtronset/beets-filetote/releases/tag/v1.3.7
[1.3.6]: https://github.com/gtronset/beets-filetote/releases/tag/v1.3.6
[1.3.5]: https://github.com/gtronset/beets-filetote/releases/tag/v1.3.5
[1.3.4]: https://github.com/gtronset/beets-filetote/releases/tag/v1.3.4
[1.3.3]: https://github.com/gtronset/beets-filetote/releases/tag/v1.3.3
[1.3.2]: https://github.com/gtronset/beets-filetote/releases/tag/v1.3.2
[1.3.1]: https://github.com/gtronset/beets-filetote/releases/tag/v1.3.1
[1.3.0]: https://github.com/gtronset/beets-filetote/releases/tag/v1.3.0
[1.2.0]: https://github.com/gtronset/beets-filetote/releases/tag/v1.2.0
[1.1.0]: https://github.com/gtronset/beets-filetote/releases/tag/v1.1.0
[1.0.3]: https://github.com/gtronset/beets-filetote/releases/tag/v1.0.3
[1.0.2]: https://github.com/gtronset/beets-filetote/releases/tag/v1.0.2
[1.0.1]: https://github.com/gtronset/beets-filetote/releases/tag/v1.0.1
[1.0.0]: https://github.com/gtronset/beets-filetote/releases/tag/v1.0.0
[0.4.9]: https://github.com/gtronset/beets-filetote/releases/tag/v0.4.9
[0.4.8]: https://github.com/gtronset/beets-filetote/releases/tag/v0.4.8
[0.4.7]: https://github.com/gtronset/beets-filetote/releases/tag/v0.4.7
[0.4.6]: https://github.com/gtronset/beets-filetote/releases/tag/v0.4.6
[0.4.5]: https://github.com/gtronset/beets-filetote/releases/tag/v0.4.5
[0.4.4]: https://github.com/gtronset/beets-filetote/releases/tag/v0.4.4
[0.4.3]: https://github.com/gtronset/beets-filetote/releases/tag/v0.4.3
[0.4.2]: https://github.com/gtronset/beets-filetote/releases/tag/v0.4.2
[0.4.1]: https://github.com/gtronset/beets-filetote/releases/tag/v0.4.1
[0.4.0]: https://github.com/gtronset/beets-filetote/releases/tag/v0.4.0
[0.3.3]: https://github.com/gtronset/beets-filetote/releases/tag/v0.3.3
[0.3.2]: https://github.com/gtronset/beets-filetote/releases/tag/v0.3.2
[0.3.1]: https://github.com/gtronset/beets-filetote/releases/tag/v0.3.1
[0.3.0]: https://github.com/gtronset/beets-filetote/releases/tag/v0.3.0
[0.2.2]: https://github.com/gtronset/beets-filetote/releases/tag/v0.2.2
[0.2.1]: https://github.com/gtronset/beets-filetote/releases/tag/v0.2.1
[0.2.0]: https://github.com/gtronset/beets-filetote/releases/tag/v0.2.0
