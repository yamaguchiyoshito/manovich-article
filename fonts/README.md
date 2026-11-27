# 図版再生成用フォント

同梱の2ファイルは Noto Sans CJK JP バージョン 2.004 の Regular / Bold を、図版内で使用する文字に絞ったサブセットである（2026-11-27 に FIG 36〜40 の文字を加えて再作成）。変更版のファミリー名は Manovich Diagram Sans とした。SIL Open Font License 1.1 と著作権表示を LICENSE.txt に収録した。

公開用SVGの表示にこれらのフォントは不要である。scripts/outline_svg.py が文字をパスに変換するときに用いる。編集用SVGを文字のまま表示する場合はこのフォントをインストールするか、Noto Sans CJK JP を利用できる環境を使う。

文字を追加して不足するグリフが生じた場合は、完全版フォントのパスを MANOVICH_FONT_REGULAR と MANOVICH_FONT_BOLD に指定し、python build.py --figures --refresh-fonts を実行する。
