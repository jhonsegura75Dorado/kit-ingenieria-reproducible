# Kit de ingeniería reproducible

## Architecture decision

The project uses a modular monolith with incremental ports and adapters. Business rules remain independent from command-line interfaces and infrastructure.

- [ADR-001: Initial architecture](docs/adr/ADR-001-initial-architecture.md)
- [C4 system context](docs/architecture/context.md)

Runtime configuration is loaded from environment variables. Real secrets must never be committed to the repository.

[![Quality Gate][ci-badge]][ci-workflow]

Plantilla reproducible para proyectos de ingeniería Python, datos y machine learning.

## Instalación

    git clone https://github.com/jhonsegura75Dorado/kit-ingenieria-reproducible.git
    cd kit-ingenieria-reproducible
    uv sync --locked --all-groups

## Ejecución

    uv run kit-ingenieria-reproducible

Resultado esperado:

    Approval rate: 80.0%

## Quality gate

    uv run pre-commit install
    uv run pre-commit run --all-files

El quality gate ejecuta Ruff, Mypy estricto y Pytest con cobertura mínima del 80 %.

## Reproducibilidad

- `pyproject.toml` declara dependencias y herramientas.
- `uv.lock` fija las versiones resueltas.
- `.python-version` establece Python 3.12.
- GitHub Actions ejecuta los controles en Linux.

[ci-badge]: https://github.com/jhonsegura75Dorado/kit-ingenieria-reproducible/actions/workflows/ci.yml/badge.svg?branch=main
[ci-workflow]: https://github.com/jhonsegura75Dorado/kit-ingenieria-reproducible/actions/workflows/ci.yml