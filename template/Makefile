SHELL := /bin/sh
PYTHON ?= python
OP_ENVIRONMENT_ID ?=
COMPOSE := docker compose

.PHONY: setup lock stack-up stack-down data-download data-approve features train-rf tune-lgbm train-tabicl train-tabpfn evaluate report reproduce-core reproduce reproduce-with-tabpfn api web test lint typecheck validate

setup:
	uv sync --all-groups

lock:
	uv lock

stack-up:
	@test -n "$(OP_ENVIRONMENT_ID)" || (echo "Set OP_ENVIRONMENT_ID for 1Password runtime injection"; exit 1)
	op run --environment "$(OP_ENVIRONMENT_ID)" -- $(COMPOSE) up -d postgres minio minio-init mlflow

stack-down:
	$(COMPOSE) down

data-download:
	@test -n "$(OP_ENVIRONMENT_ID)" || (echo "Set OP_ENVIRONMENT_ID for 1Password runtime injection"; exit 1)
	op run --environment "$(OP_ENVIRONMENT_ID)" -- $(COMPOSE) run --rm secure-download

data-approve:
	$(COMPOSE) build dev
	$(COMPOSE) run --rm secure-etl

features:
	uv run dbt run --project-dir dbt --profiles-dir dbt

train-rf:
	uv run python pipelines/training/train_rf.py

tune-lgbm:
	uv run python pipelines/training/train_lgbm.py

train-tabpfn:
	@test "$${TABPFN_NONCOMMERCIAL_ACK:-0}" = 1 || (echo "Set TABPFN_NONCOMMERCIAL_ACK=1 after license review"; exit 1)
	@test -n "$${TABPFN_TOKEN:-}" || (echo "Inject TABPFN_TOKEN via 1Password"; exit 1)
	uv run --group tabpfn python pipelines/training/train_tabpfn.py

train-tabicl:
	uv run --group tabicl python pipelines/training/train_tabicl.py

evaluate:
	uv run python pipelines/evaluation/evaluate.py

report: evaluate
	uv run python reports/generate_report.py

reproduce-core: data-approve features train-rf tune-lgbm evaluate report

reproduce: reproduce-core train-tabicl report

reproduce-with-tabpfn: reproduce-core train-tabpfn report

api:
	uv run uvicorn apps.api.main:app --reload

web:
	uv run streamlit run apps/web/app.py

test:
	uv run pytest

lint:
	uv run ruff check .

typecheck:
	uv run mypy src apps secure_etl pipelines

validate: lint typecheck test
