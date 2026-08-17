# ADR-001: Use a modular monolith with incremental ports and adapters

- Status: Accepted
- Date: 2026-08-16
- Owner: Jhon S

## Context

This repository is a reusable Python engineering template for data, ML, and AI projects.

The first version contains a command-line entry point and a pure function that calculates an approval rate. Future versions may interact with databases, APIs, message brokers, and model services.

The architecture must remain testable, reproducible, and understandable without introducing abstractions that have no current use.

## Decision drivers

- Keep business rules independent from frameworks and infrastructure.
- Run unit tests without network or database access.
- Support future external integrations.
- Keep the initial project simple.
- Make architectural decisions explicit and reviewable.

## Options considered

### Option 1: Flat package

Keep the CLI, business rules, configuration, and future integrations in the package root.

Advantages:

- Minimal initial structure.
- Few files.

Disadvantages:

- Responsibilities become mixed as the project grows.
- Infrastructure can become coupled to business rules.

### Option 2: Full hexagonal architecture immediately

Create application, domain, ports, adapters, and infrastructure packages before they are required.

Advantages:

- Explicit boundaries from the beginning.
- Suitable for systems with several external integrations.

Disadvantages:

- Too much structure for the current project.
- Creates interfaces without real consumers.
- Increases cognitive cost.

### Option 3: Modular monolith with incremental ports and adapters

Separate the CLI adapter from the pure domain. Introduce formal ports only when a database, API, queue, filesystem, or model service is required.

Advantages:

- Clear dependency direction.
- Low initial complexity.
- Allows gradual evolution toward hexagonal architecture.

Disadvantages:

- Requires discipline when new integrations are added.
- Some modules will be introduced later.

## Decision

Use Option 3: a modular monolith with incremental ports and adapters.

The initial package layout will be:

    src/kit_ingenieria_reproducible/
        __init__.py
        cli.py
        domain/
            __init__.py
            metrics.py

The dependency rules are:

1. The domain contains pure business rules.
2. The domain does not import CLI, frameworks, databases, or network clients.
3. The CLI is an inbound adapter that calls the domain.
4. External systems will be accessed through typed ports.
5. Infrastructure adapters will implement those ports.
6. Application configuration will come from environment variables.
7. Secrets will never be committed to Git.
8. Commits will follow Conventional Commits such as `feat:`, `fix:`, `test:`, `docs:`, and `ci:`.

No outbound port is required in version 0.1 because the application does not access an external system.

## Consequences

### Positive

- Business rules remain easy to test.
- The command-line interface can change without changing the domain.
- Future integrations have a defined architectural location.
- The project avoids premature abstraction.

### Negative

- Files must be moved from the initial flat layout.
- Import paths and tests must be updated.
- Contributors must respect the dependency rules.

## Validation

The decision is considered successful when:

- The CLI runs with `uv run kit-ingenieria-reproducible`.
- Domain tests run without external services.
- Ruff, Mypy, Pytest, and pre-commit pass.
- GitHub Actions reports a green quality gate.
- A clean clone can be installed with the locked environment.