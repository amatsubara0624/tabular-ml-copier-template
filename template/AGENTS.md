# {{ project_name }} エージェント指示 / Agent instructions

## 正本 / Source of truth

このファイルはCodex、Claude Code、Cursorで共有するプロジェクト契約です。
再利用する処理は`src/{{ package_name }}/`に置き、ノートブックは探索用成果物として
扱います。Rawデータや秘密情報をこのリポジトリへ置かないでください。

This file is the shared project contract for Codex, Claude Code, and Cursor.
Keep reusable behavior in `src/{{ package_name }}/` and keep notebooks as
exploration artifacts. Do not put raw or secret data in this repository.

## MLの意思決定境界 / ML decision boundary

人は目的変数、指標、交差検証方針、リーケージ判断、事業制約、モデル採用を担います。
エージェントは実装、再現可能な実験、比較、エラー分析、レポート草案を担います。

The human owns the target, metric, cross-validation policy, leakage decisions,
business constraints, and model adoption. The agent owns implementation,
repeatable experiments, comparisons, error analysis, and draft reporting.

## 安全ルール / Safety rules

- Rawデータは`$SECURE_RAW_ROOT/{{ project_slug }}/`の下に残します。
- 開発コンテナは承認済みデータだけを読み、Dockerソケット、ホストのホーム、
  特権capabilityをマウントしません。
- 秘密情報は1Password Developer Environmentから実行時だけ注入します。
- トークン、パスワード、認証情報、モデル重み、Rawデータをコミットしません。
- テスト分割をチューニングや閾値選択に使いません。

- Raw data must remain under `$SECURE_RAW_ROOT/{{ project_slug }}/`.
- Development containers may read only approved data and may not mount the
  Docker socket, host home directory, or privileged capabilities.
- Secrets are runtime-only values from 1Password Developer Environments.
- Never commit tokens, passwords, credentials, model weights, or raw data.
- Never use the test split for tuning or threshold selection.

## ワークフロー / Workflow

`EDA -> hypothesis -> experiment -> compare -> error analysis -> validation -> src -> test -> report`

共通インターフェースにはMakefile、実験の正本にはMLflowを使います。再現可能な
実行ごとにGit SHA、データ/DVCリビジョン、seed、特徴量セット、環境、モデル版を
記録します。

Use the Makefile as the common interface and MLflow as the experiment source of
truth. Record Git SHA, data/DVC revision, seed, feature set, environment, and
model version for every reproducible run.
