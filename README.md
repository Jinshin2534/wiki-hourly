# wiki-hourly

1時間ごとに、ランダムなWikipedia記事をデスクトップ通知する小さなCLIです。macOS、Linux（`notify-send`）、Windowsに対応し、追加のPythonパッケージは不要です。

## インストール

Python 3.10以上が必要です。

```bash
git clone https://github.com/Jinshin2534/wiki-hourly.git
cd wiki-hourly
python3 -m pip install .
```

## 使い方

```bash
# 1時間ごとに日本語版Wikipediaから通知
wiki-hourly

# 動作確認（通知は出さず、1回だけターミナルへ表示）
wiki-hourly --once --dry-run

# 英語版を30分ごとに通知
wiki-hourly --language en --interval 30
```

停止するときは `Ctrl+C` を押してください。バックグラウンドで常時動かす場合は、OSのログイン項目やsystemdなどに `wiki-hourly` を登録してください。

## 開発

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT
