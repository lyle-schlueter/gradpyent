# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.10.1] - 2026-07-26
### Added
- `.github/dependabot.yml` for `github-actions` and `pip` ecosystem
  updates (weekly), to catch version drift automatically.
- Specific Python version classifiers (3.10-3.14) alongside the
  generic "Python :: 3" classifier.
- README badges: CI status, PyPI version, Python versions, license.

### Fixed
- `sphinx.ext.intersphinx` was declared as a Sphinx extension but had
  no mapping configured, making it a no-op. Added a mapping to
  Python's own docs.

## [0.10.0] - 2026-07-25
### Fixed
- KML string decoding swapped the red and blue channels, so a color
  encoded to KML did not decode back to itself.
- KML string parsing required a `#` prefix and 9 characters; it now
  accepts the 8-character, no-`#` format that the encoder actually
  produces (and that the README documents).
- `gradient_start`/`gradient_end` string inputs now accept the
  `"rgb(r,g,b)"` / `"RGB(r,g,b)"` format shown in the README; it was
  previously undocumented-but-broken.
- `RGB` defined `__eq__` without `__hash__`, making instances
  unhashable; added a matching `__hash__`.
- `RGB(True, False, True)` previously passed validation silently
  (`bool` is a subclass of `int`); booleans are now rejected.
- README's license link pointed at a nonexistent `LICENSE.md`; fixed
  to point at the actual `LICENSE` file.
- Sphinx docs failed to build cleanly: the Markdown README was being
  parsed as raw RST (garbling code fences), its own in-page
  table-of-contents links didn't resolve, and a `_static` directory
  referenced in `conf.py` didn't exist. All fixed; docs now build
  with zero warnings under `sphinx-build -W`.

### Added
- `py.typed` marker (PEP 561) so type checkers recognize the package
  as typed.
- `notebooks` optional-dependency extra (matplotlib, numpy, pandas)
  so `notebooks/demo.ipynb` is actually runnable from a fresh install.

### Changed
- **License changed from MIT to BSD 3-Clause.**
- Bumped `actions/checkout`, `actions/setup-python`, `actions/cache`,
  `actions/upload-artifact`, `actions/download-artifact` to current
  major versions in CI workflows.
- Widened the CI test matrix to include Python 3.13 and 3.14.
- Raised the coverage `fail_under` floor from 40% to 85% to match
  actual coverage (~94%).
- Added ruff `per-file-ignores` for `tests/` to cut lint noise from
  test-only patterns (bare `assert`, missing test docstrings, etc.);
  disabled `CPY001` (per-file copyright headers) project-wide.
- Corrected ruff's `target-version` from `py312` to `py310` to match
  `requires-python`'s actual floor.

### Removed
- Dead Python<3.8 `importlib_metadata` fallback in `__init__.py`
  (package requires Python >= 3.10).
- Unused `_verify_two_char_hex` helper in `formats.py`.

## [0.9.5] - 2025-05-12
### Changed
- Docs/CI tweaks (`deploy-docs.yml`, `pyproject.toml`).

## [0.9.4] - 2025-05-12
### Changed
- Docs/CI tweaks (`deploy-docs.yml`, `pyproject.toml`, `docs/gradpyent.rst`, `README.md`).

## [0.9.3] - 2025-05-12
### Changed
- Require Python >= 3.10
- Switched to `ruff` for linting/formatting
- Dropped `pandas` requirement
- Flatten directory structure
- Updated github actions

## [0.2.1] - 2023-08-23
### Added
- Sphinx documentation
- docs deploy to GitHub pages action

### Changed
- Linting and tests separated, tests using matrix versions
- Minimum python version is now 3.8

## [0.1.6] - 2021-08-10
### Changed
- .github/workflows/publish-to-pypi.yml

## [Unreleased] - 2023-08-09
### Changed
- README.md, better documentation
- CHANGELOG.md, this changelog
- notebooks/demo.ipynb, added more examples