import argparse
import sys

def run_make():
    """makeコマンドの処理"""
    print("`make`コマンドが実行されました。")
    print("（処理は未実装です）")

def run_list():
    """listコマンドの処理"""
    print("`list`コマンドが実行されました。")
    print("（処理は未実装です）")

def run_config(file_path):
    """configコマンドの処理"""
    print(f"`config`コマンドが実行されました。")
    print(f"設定ファイルパス: {file_path}")
    print("（処理は未実装です）")

def run_test():
    """testコマンドの処理"""
    print("`test`コマンドが実行されました。")
    print("（処理は未実装です）")

def run_version():
    """versionコマンドの処理"""
    print("`version`コマンドが実行されました。")
    print("（処理は未実装です）")

def main():
    """コマンドライン引数を解釈し、対応する関数を実行する"""
    parser = argparse.ArgumentParser(
        description="task_alarm: Markdownファイルからタスクを読み込みアラームを設定するアプリケーション"
    )
    subparsers = parser.add_subparsers(dest="command", help="利用可能なコマンド")
    subparsers.required = True

    # make
    parser_make = subparsers.add_parser("make", help="ファイルの変更を監視し、アラームを常駐させます")
    
    # list
    parser_list = subparsers.add_parser("list", help="現在のアラームを一度だけ抽出し、一覧表示します")

    # config
    parser_config = subparsers.add_parser("config", help="監視対象のMarkdownファイルパスを設定します")
    parser_config.add_argument("file_path", help="設定するMarkdownファイルのパス")

    # test
    parser_test = subparsers.add_parser("test", help="単体テストを実行します")

    # version
    parser_version = subparsers.add_parser("version", help="アプリケーションのバージョン情報を表示します")

    args = parser.parse_args()

    if args.command == "make":
        run_make()
    elif args.command == "list":
        run_list()
    elif args.command == "config":
        run_config(args.file_path)
    elif args.command == "test":
        run_test()
    elif args.command == "version":
        run_version()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
