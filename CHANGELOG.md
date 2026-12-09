# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

### Added

* Added a Copier template for COMPAS 3 packages: uv with dependency groups, ruff, pyright, pytest with doctests, MkDocs, and compas-actions v2 workflows for checks, release pull requests and trusted publishing.
* Added a question for the oldest supported Python version, which sets `requires-python`, the ruff target, the pyright version and the test matrix.
* Added `copier update` support, so generated packages can pull later template changes.

### Changed

* Changed the generated docs to use the COMPAS icon as logo, a visible favicon, and `latest` as the default version in the selector, matching the COMPAS docs.

### Removed

* Removed the cookiecutter template. It remains available at tag `cookiecutter`.
