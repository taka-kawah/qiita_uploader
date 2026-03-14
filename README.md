# qiita-uploader

ローカルの Markdown ファイルを Qiita に投稿する CLI ツールです。

## 機能

- Markdown ファイルを指定して Qiita に新規投稿
- タイトル・タグ・公開/非公開の設定
- 引数はコマンドライン引数またはインタラクティブな入力で指定可能

## 必要な環境

- Python 3.13 以上
- [uv](https://docs.astral.sh/uv/)

## セットアップ

### 環境変数の設定

| 変数名 | 説明 |
|---|---|
| `QIITA_WRITE_TOKEN` | Qiita の書き込みトークン（[設定ページ](https://qiita.com/settings/tokens/new)で発行） |
| `DIR_DOC` | 記事ファイルのルートディレクトリ（`$DIR_DOC/vaults/` 配下のファイルを参照） |

```bash
export QIITA_WRITE_TOKEN=your_token_here
export DIR_DOC=/path/to/your/docs
```

### インストール

```bash
uv tool install .
```

## 使い方

### コマンドライン引数で指定

```bash
qup --path <ファイルパス> --title <タイトル> --tags <タグ> [--private y]
```

| 引数 | 説明 |
|---|---|
| `--path` | `$DIR_DOC/vaults/` からの相対パス（例: `article.md`） |
| `--title` | 記事のタイトル |
| `--tags` | タグ（カンマ区切り、例: `Python,CLI`） |
| `--private` | `y` を指定すると限定共有記事として投稿 |

### 例

```bash
qup --path my_article.md --title "はじめての CLI ツール" --tags "Python,CLI,Qiita"
```

### インタラクティブモード

引数を省略すると対話形式で入力できます。

```bash
qup
# type your article path
# > my_article.md
# type your title
# > はじめての CLI ツール
# type your tags separated by comma
# > Python,CLI,Qiita
```

## ディレクトリ構成

```
qiita_uploader/
├── main.py
└── modules/
    ├── domain/
    │   ├── article.py      # データクラス (Article, ArticleWithPath)
    │   └── error.py        # カスタムエラー
    ├── presentation/
    │   └── args.py         # CLI 引数のパース
    ├── repo/
    │   ├── md_file.py      # Markdown ファイルの読み込み
    │   └── qiita.py        # Qiita API クライアント
    └── service/
        └── uploader.py     # アップロードのユースケース
```
