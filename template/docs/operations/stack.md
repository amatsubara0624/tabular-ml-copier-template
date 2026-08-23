# ローカル・外部スタック運用 / Local and external stack operations

## 日本語

標準ComposeスタックはPostgreSQL、MinIO、MLflowをローカルで起動し、ポートは
loopbackのみに公開します。アプリケーションは`MLFLOW_TRACKING_URI`と
`MLFLOW_S3_ENDPOINT_URL`を読み、実行時環境変数またはレビュー済みCompose上書きで
承認済みの外部スタックを選べます。

外部認証情報を追跡対象ファイルへ追加しません。エンドポイント変更と認証情報の注入は
1Password Developer Environmentで行います。

## English

The default Compose stack runs PostgreSQL, MinIO, and MLflow locally with
loopback-only ports. The application reads `MLFLOW_TRACKING_URI` and
`MLFLOW_S3_ENDPOINT_URL`, so an approved external stack can be selected by
runtime environment variables or a reviewed Compose override.

Do not add external credentials to tracked files. Keep endpoint changes and
credential injection in the 1Password Developer Environment.
