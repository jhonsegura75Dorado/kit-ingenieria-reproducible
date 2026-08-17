# Quality baseline

- Date: 2026-08-16
- Environment: Windows, CPython 3.12.13, uv 0.12.3

## Reproduction command

    uv sync --locked --all-groups
    uv run pre-commit run --all-files
    uv run pytest

## Results

| Metric | Result | Acceptance threshold |
|---|---:|---:|
| Automated tests | 12 passed | All tests pass |
| Line coverage | 100% | At least 80% |
| Branch coverage | 100% | At least 80% |
| Ruff lint | Passed | Zero violations |
| Ruff format | Passed | Zero formatting differences |
| Mypy strict | Passed | Zero type errors |
| Pre-commit | Passed | All hooks pass |

The latest CI status is available through the Quality Gate badge in the project README.