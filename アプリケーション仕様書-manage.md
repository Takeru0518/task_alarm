## manage.py 仕様

### 概要
`manage.py` は、アプリ全体の挙動を統括するエントリーポイントとして機能する。  
コマンドライン引数を通じて、アプリの主要操作（起動・停止・設定・テスト実行など）を一元的に管理する。  

---

### コマンド一覧

| コマンド名 | 機能概要 | 対応処理モジュール |
|-------------|-----------|--------------------|
| `make`      | 常駐監視を開始し、アラームを生成・通知する | `src/main.py` |
| `list`      | 現在のMDファイルからアラームを抽出して一覧表示（監視なし） | `src/parser.py` |
| `config`    | 対象MDファイルのパス設定・変更 | `config.json` |
| `test`      | 単体テストの実行 | `pytest` or `unittest` |
| `version`   | バージョン情報を表示 | `__version__` 定数 |

---

### コマンド詳細仕様

#### `python manage.py make`

- **動作内容**

  1. 設定ファイル (`config.json`) から対象MDファイルパスを読み込む  
  2. 該当MDファイルを初回読み込み → アラームリスト生成 → CLIに一覧表示  
  3. `watcher.py` を起動し、ファイルの変更を監視  
  4. 変更検知時に `parser.py` を呼び出して再パース  
  5. リスト更新メッセージを表示  
  6. 時刻到達時に `notifier.py` 経由でWindowsトースト通知  

- **CLI表示例**
  > python manage.py run
  監視を開始しました: ./examples/sample.md
  最新のアラーム一覧:
  1. 2025-09-02 10:00 - チームMTG (https://zoom.us/xxxx)
  2. 2025-09-02 13:30 - 論文執筆
  [INFO] ファイル変更を検知しました。アラームリストを更新しました。


---

#### `python manage.py list`

動作内容

- 監視を行わず、現在のMDファイルから一度だけアラームリストを生成・表示  
- `parser.py` のみ利用  

- **CLI表示例**

  > python manage.py list
  現在のアラーム一覧:
  1. 2025-09-02 10:00 - チームMTG (https://zoom.us/xxxx)
  2. 2025-09-02 13:30 - 論文執筆


---

#### `python manage.py config`

- **動作内容**
  - 対象のMarkdownファイルパスを設定  
  - 設定内容を `config.json` に保存  

- **CLI例**

  > python manage.py config ./examples/sample.md
  設定を保存しました: ./examples/sample.md


- **保存ファイル例 (`config.json`)**

  ```json
  {
    "target_file": "./examples/sample.md"
  }
  ```

---

#### `python manage.py test`

- **動作内容**
  - `pytest` または `unittest` を呼び出して全テスト実行  
  - 成功/失敗のサマリを表示  

- **CLI例**

  > python manage.py test
  Running unit tests...
  All tests passed (3/3)


---

#### `python manage.py version`

- **動作内容**
  - アプリのバージョン番号を表示  
  - `src/__init__.py` に定義された `__version__` を参照  

- **CLI例**
  > python manage.py version
  task_alarm version 1.0.0

---

### 対応する仕様書セクション

| manage.py コマンド | 対応する仕様書項目 |
|------------------|------------------|
| `make`           | 6. 基本動作フロー |
| `list`           | 5. アラーム抽出ルール |
| `config`         | 4. 入出力仕様（入力ファイル設定） |
| `test`           | 8. エラー・例外処理の検証 |
| `version`        | メタ情報 |
