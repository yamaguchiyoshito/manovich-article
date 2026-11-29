# ニューメディアの言語――文化は何を操作可能にしてきたか

レフ・マノヴィッチ『ニューメディアの言語』（*The Language of New Media*, MIT Press, 2001）を、原著の章立てに沿って 40 点の図解とともに読む解説記事です。図はすべてこの記事のために描いた模式図で、原著の図版の転載ではありません。末尾の応用二章は原著の主張ではなく、記事独自の考察です。

## 読む

| 方法 | 場所 |
|---|---|
| ブラウザで読む | https://yamaguchiyoshito.github.io/manovich-article/ |
| 単一 HTML をダウンロードして読む | [Releases](https://github.com/yamaguchiyoshito/manovich-article/releases) の `manovich-language-of-new-media.html`（全 40 図を内包、外部接続不要） |
| 図だけを使う | Releases の `manovich-figures.zip`（SVG と PNG の各 40 点）。出典表示は [LICENSE-CONTENT.md](LICENSE-CONTENT.md) の書式で |
| Markdown で読む | [ARTICLE.md](ARTICLE.md)（記事の正本。図は `figures/` の SVG） |

## 構成

| パス | 内容 |
|---|---|
| ARTICLE.md | 記事の正本（約 14,600 字、40 図）。序論、原著第 1〜6 章の解説、応用 I・II、結論 |
| index.html | 記事と全図を一つにまとめた HTML。`build.py` が生成する |
| figures/ | 公開用の SVG 40 点（文字はパス化済み）。`figures/png/` に幅 2080px の PNG 版。画像単独で借用する場合はこちらを使える |
| sources/svg/ | 文字を編集できる SVG |
| scripts/ | 図版の生成コード、共通描画部品、パス化、ルール検査 |
| fonts/ | 図版再生成用のフォントサブセット（Noto Sans CJK JP 2.004、OFL） |
| WRITING_RULES.md / FIGURE_RULES.md | 執筆ルールと図版ルール |
| FIGURES.md | 図ごとの内容、掲載位置、分類 |
| REPOSITORY.md | 閲覧・編集・再生成の手順 |
| VALIDATION.md | 実施した確認の記録 |
| claudedocs/ | 制作過程の記録（計画、レビュー、図の追加判定、HTML の設計根拠） |

図の注記には三つの分類を記しています。原著の章・節の内容を図にした「原著の図式化」、記事の読解のために構成した「解説のための構成」、原著にない主張を含む「理論的拡張」です。

## 再生成する

本文を編集したら HTML を作り直します。

```bash
python3 build.py
```

```bash
python3 scripts/check_article.py
```

図を作り直すには fonttools が必要です。

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

```bash
.venv/bin/python build.py --figures
```

詳しくは [REPOSITORY.md](REPOSITORY.md) を参照してください。

## ライセンス

- 記事本文と図版: [CC BY 4.0](LICENSE-CONTENT.md)
- コード（`build.py`、`scripts/`）: [MIT License](LICENSE)
- フォントサブセット（`fonts/`）: SIL Open Font License 1.1（`fonts/LICENSE.txt`）

## 原典

Lev Manovich, *The Language of New Media*, Cambridge, Mass.: MIT Press, 2001.
レフ・マノヴィッチ『ニューメディアの言語――デジタル時代のアート、デザイン、映画』堀潤之訳、みすず書房、2013 年。
著者公式サイト: https://manovich.net/index.php/projects/language-of-new-media

本記事の章・節名と英語原題は、公式サイトで公開されている全文 PDF の目次と照合しています。原著の本文や図版は含んでいません。
