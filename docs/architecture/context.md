# C4 system context

This Level 1 diagram shows who uses the reproducible engineering kit and which external systems participate in its lifecycle.

```mermaid
flowchart TB
    developer["Person: Developer or data professional"]
    kit["Software system: Reproducible Engineering Kit"]
    github["External system: GitHub and GitHub Actions"]
    pypi["External system: Python Package Index"]

    developer -->|"installs, runs, and extends"| kit
    developer -->|"pushes versioned changes"| github
    github -->|"checks out and validates"| kit
    kit -->|"downloads locked dependencies through uv"| pypi
```

## System responsibility

The kit provides a reproducible Python project structure with dependency locking, automated tests, static analysis, and continuous integration.

## External relationships

- A developer installs, runs, tests, and extends the kit.
- GitHub stores the repository and triggers the quality gate.
- GitHub Actions validates the project in a clean Linux environment.
- uv obtains the locked Python dependencies from the Python Package Index.

## Boundary

The software system includes the Python source code, tests, project configuration, and engineering documentation.

GitHub, GitHub Actions, and the Python Package Index remain external systems. Environment variables are runtime configuration, not separate software systems.