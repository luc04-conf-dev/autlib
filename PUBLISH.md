Publishing guide for autlib

1) Prepare environment

- Create and activate a virtualenv:
  python -m venv .venv
  source .venv/bin/activate

- Install tooling:
  python -m pip install --upgrade pip build twine

2) Build distributions

  python -m build

Artifacts will be in dist/

3) Test upload to Test PyPI (recommended)

- Create an account at https://test.pypi.org/
- Create an API token (Account -> API tokens -> Add token)
- Upload with the token:
  TWINE_USERNAME="__token__" TWINE_PASSWORD="<TEST_PYPI_TOKEN>" \
    python -m twine upload --repository testpypi dist/*

- Install from TestPyPI to verify:
  pip install --index-url https://test.pypi.org/simple/ autlib

4) Publish to PyPI

- Create an API token at https://pypi.org/manage/account/
- Add the token to GitHub secrets as PYPI_API_TOKEN (if using Actions)
- Upload:
  TWINE_USERNAME="__token__" TWINE_PASSWORD="<PYPI_TOKEN>" python -m twine upload dist/*

5) GitHub Actions (optional)

- Push a tag like v0.1.0: git tag v0.1.0 && git push --tags
- The workflow .github/workflows/publish.yml triggers on tag pushes and will
  use the PYPI_API_TOKEN secret to upload.

Notes
- PyPI does not allow re-uploading the same version string; bump version in
  pyproject.toml for every release.
- Use Test PyPI to validate packaging before publishing to the real index.
