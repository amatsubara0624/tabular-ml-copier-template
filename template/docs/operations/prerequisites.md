# 前提条件 / Prerequisites

- Python 3.12とuv / Python 3.12 and uv
- Docker EngineとComposeプラグイン / Docker Engine and the Docker Compose plugin
- 秘密情報用Developer Environmentを備えた1Password CLI / 1Password CLI with a Developer Environment for secrets
- macOS: LightGBM実行環境には`brew install libomp` / macOS: `brew install libomp` for LightGBM

## 日本語

- Python 3.12とuv
- Docker EngineとDocker Composeプラグイン
- 秘密情報を実行時注入する1Password CLIとDeveloper Environment
- macOSではLightGBMのネイティブ実行環境に`brew install libomp`

完全なデータ取得と3モデル再現は、これらの実行環境が揃った場合だけ行います。
TabICLのチェックポイントは実行時に取得し、リポジトリ外へ保管します。オフラインの
単体・静的・fixture検査にはKaggle認証、Docker、モデル重みは不要です。

## English

- Python 3.12 and uv
- Docker Engine and the Docker Compose plugin
- 1Password CLI with a Developer Environment for secret-backed commands
- macOS: `brew install libomp` for the LightGBM native runtime

The full data and three-model reproduction is intentionally gated behind these
runtime prerequisites. TabICL downloads its checkpoint at runtime and does not
require a token; keep the checkpoint outside the repository. Offline unit,
static, and fixture checks do not require Kaggle credentials, Docker, or model
weights.
