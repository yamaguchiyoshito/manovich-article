# 閲覧・編集・再生成

## ダウンロード

GitHub の Releases から次の2ファイルを取得できる。

| ファイル | 内容 |
|---|---|
| manovich-language-of-new-media.html | 全40図を内包した単一 HTML。ダウンロードしてブラウザで開くだけで読める |
| manovich-figures.zip | 公開用 SVG 40点、PNG 40点（幅 2080px）、FIGURES.md、figures.json |

配布ファイルは `python3 build.py --dist` で `dist/` に生成する（`dist/` は git 管理外）。

## 閲覧

index.html を開く。全40図、本文、スタイル、拡大表示の処理を一つの HTML に収録している。外部サービスやインターネット接続は不要である。

ARTICLE.md は解説記事の正本であり、figures/ の SVG を相対パスで参照する。公開用 SVG は文字もベクター化しているため、閲覧環境の日本語フォントに依存しない。画面が狭い場合、HTML では図の横スクロールまたは「図を拡大」を使用できる。

## ファイルの役割

| パス | 内容 |
|---|---|
| ARTICLE.md | 解説記事の正本。原典の章立てに沿った構成 |
| WRITING_RULES.md | 本文の執筆ルール（文体、三層の区別、図の組み込み方、用語） |
| FIGURE_RULES.md | 図版の統一ルール（帯、題・副題・注記、文字、色、線、検証） |
| index.html | 全40図を内包した単一 HTML |
| figures/fig-01.svg〜fig-40.svg | 閲覧・配布用の SVG。表示文字をパス化 |
| figures/png/fig-01.png〜fig-40.png | 借用しやすい PNG 版（幅 2080px、SVG の2倍）。`build.py --png` で生成 |
| sources/svg/fig-01.svg〜fig-40.svg | 文字を編集できる SVG |
| sources/geometry.json | パス化時に記録した各ラベルの描画領域 |
| scripts/figures_01_12.py 他 | 図ごとの個別レイアウト（13〜24、25〜35、36〜40 も同様） |
| scripts/svgkit.py | 共通の描画部品・色・文字設定。題・副題・注記の上限と分類を検査 |
| scripts/outline_svg.py | 文字のパス化とフォントサブセット作成 |
| scripts/check_article.py | 本文と図版のルール検査（標準ライブラリのみ） |
| scripts/article.css / article.js | HTML に埋め込むスタイルと拡大表示。設計根拠は claudedocs/HTML_STYLE.md |
| fonts/ | 再生成用サブセットフォントとライセンス |
| figures.json | 図番号、ファイル、サイズ、ラベルの対応情報 |
| FIGURES.md | 図ごとの内容、掲載位置、分類 |
| VALIDATION.md | 実施した確認とその範囲 |
| claudedocs/PLAN.md | 改訂の計画書と判断事項 |
| claudedocs/REVIEW.md | 通読レビューの指摘と反映記録 |
| claudedocs/FIGURE_CANDIDATES.md | 図の追加候補の判定 |
| claudedocs/HTML_STYLE.md | HTML の文字・行長・余白・色・図の縮尺の設計根拠 |

## 本文を編集する

ARTICLE.md を変更し、プロジェクト直下で次を実行する。Python 標準ライブラリのみを使用する。

```bash
python3 build.py
```

```bash
python3 scripts/check_article.py
```

## 図を再生成する

Python 3.10 以降と fonttools を使用する。検証時は Python 3.13.4、fonttools 4.61.1。

```bash
python3 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements.txt
```

```bash
.venv/bin/python build.py --figures
```

個別レイアウトの Python コードから、編集用 SVG とパス化 SVG を再生成し、HTML を更新する。各図のレイアウトは専用コードで定義している。題・副題・注記がルールに反する場合は生成時に停止する。

編集用 SVG を Inkscape などで直接修正することもできる。その場合は、レイアウト生成を省き、次の順で公開用 SVG と HTML だけを更新する。

```bash
.venv/bin/python scripts/outline_svg.py
```

```bash
python3 build.py
```

直接編集後に `build.py --figures` を実行すると、専用コードの内容で編集用 SVG が上書きされる。

図に新しい文字を追加して同梱フォントにグリフがない場合、パス化が停止する。Noto Sans CJK JP 2.004（notofonts/noto-cjk の Sans/OTF/Japanese）の Regular と Bold のパスを `MANOVICH_FONT_REGULAR` と `MANOVICH_FONT_BOLD` に指定し、`build.py --figures --refresh-fonts` を実行する。同じ版を使えば既存図の字形は変わらない。

## PNG を生成する

rsvg-convert（librsvg）が必要である。macOS は `brew install librsvg`、Debian 系は `apt install librsvg2-bin`。

```bash
python3 build.py --png
```

## 描画を確認する

```bash
rsvg-convert -w 1040 figures/fig-01.svg -o fig-01.png
```

HTML は任意の静的サーバで開く。

```bash
python3 -m http.server 8765
```

## 図の位置づけ

すべて解説用の独自図解である。各図の注記に「原著の図式化」「解説のための構成」「理論的拡張」の分類を記した。図の掲載順は記事の論理展開に合わせているため、図番号の昇順とは一致しない。掲載位置は FIGURES.md に記載した。
