# Local checks

Use a Python 3.11 virtual environment as described in the [project guide](../README.md)
and Node.js 22. From the repository root, install the development dependencies.

```sh
python -m pip install -e ./ml -r api/requirements.txt -r api/requirements-dev.txt -r ml/requirements.txt -r ml/requirements-dev.txt
npm ci --prefix frontend
```

Run `bash scripts/pre-commit-checks.sh` or `.\scripts\pre-commit-checks.bat`
on Windows. Both run TypeScript, ESLint, Jest, mypy, Ruff and pytest.
The Bash version also builds the [API image](../api/README.md#local-docker-run)
when Docker is running.

For the frontend production build, run `npm run build --prefix frontend`.
CI also checks Markdown and runs the packaged API against the sample CSV.

`bash scripts/fix-all.sh` applies formatting and lint fixes to the working tree.
Review the diff before keeping them.
