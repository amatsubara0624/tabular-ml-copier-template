# Tabular ML Copier Template

Copier template for reproducible tabular machine-learning projects. It generates
data preparation, model training and evaluation, and local serving workflows.
Raw data stays outside the project. The development stack uses approved Parquet
inputs with local PostgreSQL, MinIO, and MLflow services.

## Generate a project

With Git and [Copier](https://copier.readthedocs.io/) installed, run:

```sh
git clone https://github.com/amatsubara0624/tabular-ml-copier-template.git
cd tabular-ml-copier-template
copier copy . ../my-tabular-project
```

Open the generated project and follow its README. Local setup requires
Python 3.12 or newer, uv, and Docker with the Compose plugin. The generated
project includes a template for runtime environment variables. Supply secrets
through 1Password Developer Environments when using credential-backed commands.

## Trust and validation

The template defines no Copier `_tasks`. Review the generated commands before
running them. The repository includes no datasets, model checkpoints, or
credential values.

To run the template tests with Copier and pytest available:

```sh
python3 -m pytest -q tests
```

## License

The original template code and documentation are available under the
[MIT License](LICENSE). Generated projects include the template's copyright
and license notice. Datasets, models, checkpoints, and external dependencies
are subject to their own terms.
