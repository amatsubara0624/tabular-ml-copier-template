# {{ project_name }}

## 日本語

{{ description }}

このプロジェクトはTabular ML Copier Templateから生成されます。Rawデータは
`$SECURE_RAW_ROOT/{{ project_slug }}/`に置き、承認・検証済みのParquetだけを
開発コンテナへ公開します。

### クイックスタート

```bash
make setup
make validate
make stack-up
```

前提はPython 3.12、uv、Composeプラグイン付きDocker Engine、秘密情報を使う
ターゲット向けの1Password CLIです。macOSでは`make tune-lgbm`の前に
`brew install libomp`でLightGBMの実行依存関係を入れてください。

`make data-download`は`KAGGLE_API_TOKEN`を提供する1Password Developer
Environment経由でのみ実行してください。RandomForestとLightGBMは
`make reproduce-core`で実行します。`make reproduce`は陽性を保持したCPU
サンプルでTabICLv2も検証し、`reports/analyses/tabicl_metrics.json`へ保存します。
TabICLのコードと公式チェックポイントはBSD 3-Clauseライセンスです。チェック
ポイントは実行時に取得し、テンプレートへ同梱しません。非商用のTabPFN経路は
明示的にゲートされた`make reproduce-with-tabpfn`で引き続き利用できます。

## English

{{ description }}

This project is generated from the Tabular ML Copier Template. Raw data stays
outside the repository at `$SECURE_RAW_ROOT/{{ project_slug }}/`; only approved
and validated Parquet data is exposed to development containers.

### Quick start

Use the commands above. Prerequisites are Python 3.12, uv, Docker Engine with
the Compose plugin, and the 1Password CLI for secret-backed targets. On macOS,
install the LightGBM runtime dependency with `brew install libomp` before
`make tune-lgbm`.

Run `make data-download` only through a 1Password Developer Environment that
provides `KAGGLE_API_TOKEN`. Use `make reproduce-core` for RandomForest and
LightGBM. `make reproduce` also validates local TabICLv2 on a
positive-preserving CPU sample and writes `reports/analyses/tabicl_metrics.json`.
TabICL code and official checkpoints use the BSD 3-Clause license; checkpoints
are downloaded at runtime and are never bundled in the template. The separately
gated, non-commercial TabPFN path remains available through `make
reproduce-with-tabpfn`.

## 新規プロジェクト生成 / New project generation

テンプレートのチェックアウトで `./scripts/new-tabular-project` を実行すると、slugから新規プロジェクトを生成できます。生成先を省略すると、テンプレートの隣にプロジェクトを作成します。

```bash
./scripts/new-tabular-project my-tabular-project
```

Run the launcher above from the template checkout. It asks the remaining
Copier questions interactively and places the
default destination beside the template. Open the generated folder as the
Codex workspace before running `make setup`.

## プロジェクト構成 / Project map

| パス / Path | 役割 / Responsibility |
|---|---|
| `analysis/` | EDA, SQL, and experiment notebooks |
| `src/{{ package_name }}/` | Reusable Python library code |
| `pipelines/` | Data, training, evaluation, and inference entrypoints |
| `secure_etl/` | Raw-to-approved data boundary |
| `dbt/` | DuckDB/Parquet feature transformations |
| `apps/` | FastAPI and Streamlit interfaces |
| `reports/` | Markdown reports, tables, figures, and design brief |
| `.agents/skills/` | Project-scoped agent workflows |

## モデルガバナンス / Model governance

テンプレートはモデルを自動採用しません。比較可能な指標と来歴をMLflowへ記録し、
人がモデルと承認済み閾値を選びます。主指標はAverage Precision（PR-AUC）で、
較正とエラー診断も記録します。

The template does not auto-promote a model. It records comparable metrics and
provenance in MLflow; a human chooses the model and an approved threshold. The
primary metric is Average Precision (PR-AUC), with calibration and error
diagnostics included.

## ライセンス / License

テンプレートに由来するコードと文章は [MIT License](LICENSE) に従います。再配布する際は、元の著作権表示とライセンス文を同梱してください。データ、モデル、外部依存関係にはそれぞれの利用条件が適用されます。

Template-derived code and documentation are provided under the [MIT License](LICENSE). Keep the template notice with redistributed copies of that material. Datasets, models, and dependencies retain their own terms.
