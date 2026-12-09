<!-- Describe your change in a few sentences. -->

### What type of change is this?

- [ ] Bug fix in a **backwards-compatible** manner.
- [ ] New feature in a **backwards-compatible** manner.
- [ ] Breaking change: bug fix or new feature that involve incompatible API changes.
- [ ] Other (e.g. doc update, configuration, etc)

### Checklist

- [ ] I added a line to the `CHANGELOG.md` file in the `Unreleased` section under the most fitting heading (e.g. `Added`, `Changed`, `Removed`).
- [ ] I ran `uv run pytest`, `uv run ruff check .`, `uv run ruff format --check .` and `uv run pyright`.
- [ ] I added tests for new behaviour and documentation for new public API.
