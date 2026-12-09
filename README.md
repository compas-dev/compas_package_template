# COMPAS package template

[Copier](https://copier.readthedocs.io) template for COMPAS 3 extension packages.

A generated package comes with:

- `pyproject.toml` packaging with a `src/` layout, a typed example module and tests
- [uv](https://docs.astral.sh/uv/) for environments, with `dev` and `docs` dependency groups and a committed lock file
- [ruff](https://docs.astral.sh/ruff/), [pyright](https://microsoft.github.io/pyright/) and [pytest](https://docs.pytest.org/), including doctests
- MkDocs documentation with Material and mkdocstrings, versioned with mike
- GitHub Actions built on [compas-actions](https://github.com/compas-dev/compas-actions) v2: checks on every pull request, a changelog check, release pull requests, and trusted publishing to PyPI with a GitHub release and versioned documentation

## Usage

Generate a package:

```bash
uvx copier copy gh:compas-dev/compas_package_template compas_foo
```

Copier asks for the package name, author, GitHub owner and the oldest supported Python version. Then lock and test the new package:

```bash
cd compas_foo
git init
uv lock
uv run pytest
```

`CONTRIBUTING.md` in the generated package describes the development workflow, the release process and the one-time PyPI and GitHub setup.

## Updating a package

Packages remember the template version they were generated from in `.copier-answers.yml`. Pull in later template changes, such as new action pins, with:

```bash
uvx copier update
```

Copier merges the changes and marks conflicts for review.

## Maintaining the template

The action pins (`compas-actions` by major tag, third-party actions by SHA) and the COMPAS requirement live in `copier.yml`. The template's own CI generates packages for the oldest and newest supported Python floors and runs their checks, documentation build, packaging and release preparation.

The earlier cookiecutter template for COMPAS 1 and 2 is available at tag `cookiecutter`. Release template changes as `vX.Y.Z` tags; Copier uses the newest one by default.
