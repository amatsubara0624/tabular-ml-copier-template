# Tabular ML Copier Template

Copier template for secure, reproducible tabular machine-learning projects.

## Generate a project

```bash
copier copy . /path/to/new-project
```

The generated project keeps raw data outside the repository, uses approved
Parquet data for development, and provides a local Postgres + MinIO + MLflow
stack. The template contains no credentials or model weights.

## Trust and secrets

The template intentionally has no Copier `_tasks`. Run generated-project
commands explicitly after review. Inject secrets at runtime with your 1Password
Developer Environment; never commit `.env` files or secret values.

## Validation

The template test suite renders two projects and checks for unresolved Jinja,
secret-like values, unsafe Docker mounts, and expected interfaces.
