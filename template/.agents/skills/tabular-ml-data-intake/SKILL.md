---
name: tabular-ml-data-intake
description: Securely move approved data from the external Raw boundary into the project. / 外部Raw境界から承認済みデータを安全に取り込む。
---

## 日本語

RawをGitとエージェント開発コンテナの外に置きます。書き込み前にスキーマ、目的変数の
クラス、行数、出力ハッシュを検証します。Kaggle認証情報を表示・永続化しません。

## English

Keep Raw outside Git and outside the agent development container. Validate the
schema, target classes, row count, and output hash before writing approved
Parquet. Never print or persist Kaggle credentials.
