from __future__ import annotations

import argparse
import time

from .core import fetch_random_article, notify


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="1時間ごとにランダムなWikipedia記事を通知します")
    parser.add_argument("--language", "-l", default="ja", help="Wikipediaの言語コード (default: ja)")
    parser.add_argument("--interval", type=float, default=60, help="通知間隔（分） (default: 60)")
    parser.add_argument("--once", action="store_true", help="1回通知して終了")
    parser.add_argument("--dry-run", action="store_true", help="デスクトップ通知せず標準出力へ表示")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.interval <= 0:
        raise SystemExit("--interval は0より大きい値にしてください")

    while True:
        try:
            notify(fetch_random_article(args.language), dry_run=args.dry_run)
        except Exception as exc:
            print(f"記事の取得または通知に失敗しました: {exc}")
        if args.once:
            return 0
        time.sleep(args.interval * 60)


if __name__ == "__main__":
    raise SystemExit(main())
