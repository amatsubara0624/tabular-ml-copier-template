---
name: tabular-ml-notebook-to-src
description: Refactor validated notebook logic into tested library modules. / 検証済みノートブック処理をテスト済みモジュールへ移す。
---

## 日本語

ノートブックは探索用に残し、再利用可能な変換、学習、評価を`src/{{ package_name }}/`へ
移して、単体テストと安定したインターフェースを用意します。

## English

Keep notebooks for exploration and move reusable transformations, training, and
evaluation into `src/{{ package_name }}/` with unit tests and stable interfaces.
