"""Check ARTICLE.md and the figure sources against WRITING_RULES.md (incl. §1.5 style) and FIGURE_RULES.md.

python scripts/check_article.py          report violations, exit 1 if any
python scripts/check_article.py --quiet  print only the summary line

Standard library only. Reads ARTICLE.md, sources/svg/fig-*.svg, sources/geometry.json.
"""
from pathlib import Path
import argparse, json, re, sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = '{http://www.w3.org/2000/svg}'

# ---- rules shared with svgkit -------------------------------------------------
NOTE_CLASSES = ('原著の図式化', '解説のための構成', '理論的拡張')
BODY_SIZES = {18, 20, 22, 24, 27}          # labels drawn inside the body area
HEADER_SIZES = {15, 16, 17, 30}            # badge, series, title, subtitle, footer
SPECIAL_SIZES = {64}                       # FIG 24 quotation-mark glyph only
TITLE_MAX, SUBTITLE_MAX, FOOTER_MAX = 20, 36, 60
MAX_FIGS_PER_SECTION = 6
PALETTE = {'#19354a', '#607589', '#9aabb8', '#356bba', '#168878', '#bb7c22', '#8059ae',
           '#c45a59', '#ffffff', '#f4f7fa', '#eaf1fb', '#e7f4f0', '#fcf2df', '#f1ebf8',
           '#fbeeee', '#dae3eb', 'none'}
FORBIDDEN_TERMS = {
    '5原理': '五原理', '６つ': '六つ', 'オペレーション': '操作', '変化可能性': '可変性',
    '新しいメディア': 'ニューメディア', 'コンポジット': 'コンポジティング',
}
FIG_LINE = re.compile(r'!\[(.*?)\]\((figures/fig-(\d\d)\.svg)\)')
CAPTION_LINE = re.compile(r'\*FIG (\d\d)｜(.*)\*')


class Report:
    def __init__(self):
        self.items = []

    def add(self, where, msg):
        self.items.append((where, msg))

    def __len__(self):
        return len(self.items)


def svg_titles():
    """Return {num: (title, subtitle, footer, texts, height)} from the editable SVGs."""
    out = {}
    for path in sorted((ROOT / 'sources/svg').glob('fig-*.svg')):
        root = ET.parse(path).getroot()
        num = int(path.stem.split('-')[1])
        height = float(root.get('height'))
        texts = [(t.text or '', float(t.get('font-size')), float(t.get('y')), t.get('fill'))
                 for t in root.iter(NS + 'text')]
        title = root.find(NS + 'title').text
        title = re.sub(r'^FIG \d\d ', '', title)
        sub = next((t for t, size, y, _ in texts if size == 16 and 100 < y < 130), '')
        footer = next((t for t, size, y, _ in texts if size == 16 and abs(y - (height - 30)) < 1), '')
        out[num] = dict(title=title, subtitle=sub, footer=footer, texts=texts, height=height)
    return out


def check_figures(rep, figs):
    for num, f in figs.items():
        where = f'fig-{num:02d}'
        if len(f['title']) > TITLE_MAX:
            rep.add(where, f"題が{len(f['title'])}字（上限{TITLE_MAX}）: {f['title']}")
        if '｜' in f['title']:
            rep.add(where, '題に「｜」を含む')
        if f['subtitle']:
            if not f['subtitle'].endswith('。'):
                rep.add(where, f"副題が句点で終わらない: {f['subtitle']}")
            if len(f['subtitle']) > SUBTITLE_MAX:
                rep.add(where, f"副題が{len(f['subtitle'])}字（上限{SUBTITLE_MAX}）")
            if '理論的拡張' in f['subtitle']:
                rep.add(where, '副題に分類語を含む（注記に書く）')
        if not f['footer']:
            rep.add(where, '注記がない')
        else:
            cls = f['footer'].split('｜', 1)[0]
            if cls not in NOTE_CLASSES:
                rep.add(where, f"注記の分類が不正: {f['footer'][:24]}")
            if len(f['footer']) > FOOTER_MAX:
                rep.add(where, f"注記が{len(f['footer'])}字（上限{FOOTER_MAX}）")
        if (f['height'] % 10) or not 700 <= f['height'] <= 1120:
            rep.add(where, f"高さ {f['height']:.0f} が規定外")
        for text, size, y, fill in f['texts']:
            allowed = HEADER_SIZES if (y < 130 or abs(y - (f['height'] - 30)) < 1) else BODY_SIZES | SPECIAL_SIZES
            if size not in allowed:
                rep.add(where, f"文字サイズ {size:g} が規定外: 「{text}」")
            if fill and fill.lower() not in PALETTE:
                rep.add(where, f"文字色 {fill} がパレット外: 「{text}」")
            if '\t' in text:
                rep.add(where, f"タブ文字: 「{text}」")


def check_geometry(rep, figs):
    path = ROOT / 'sources/geometry.json'
    if not path.exists():
        rep.add('geometry', 'sources/geometry.json がない（build.py --figures を実行）')
        return
    for entry in json.loads(path.read_text(encoding='utf-8')):
        num = int(entry['figure'].split('-')[1])
        height = figs[num]['height']
        boxes = [(l['text'], l['bbox']) for l in entry['labels'] if l['bbox']]
        for text, (x0, y0, x1, y1) in boxes:
            if x0 < 0 or y0 < 0 or x1 > 1040 or y1 > height:
                rep.add(entry['figure'], f"文字がキャンバス外: 「{text}」")
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i][1], boxes[j][1]
                if a[0] < b[2] - 1 and b[0] < a[2] - 1 and a[1] < b[3] - 1 and b[1] < a[3] - 1:
                    rep.add(entry['figure'], f"文字が重なる: 「{boxes[i][0]}」と「{boxes[j][0]}」")


def check_readme(rep, figs):
    lines = (ROOT / 'ARTICLE.md').read_text(encoding='utf-8').splitlines()
    used = {}
    section = None
    figs_in_section = 0
    last_was_figure = False
    for i, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith('### ') or line.startswith('- ') or line.startswith('|'):
            rep.add(f'ARTICLE.md:{i}', 'build.py が解釈しない記法（###・箇条書き・表）')
        if line.startswith('## '):
            section = line[3:]
            figs_in_section = 0
            last_was_figure = False
            continue
        m = FIG_LINE.fullmatch(line)
        if m:
            label, path, num = m.group(1), m.group(2), int(m.group(3))
            figs_in_section += 1
            if figs_in_section > MAX_FIGS_PER_SECTION:
                rep.add(f'ARTICLE.md:{i}', f'節「{section}」の図が{MAX_FIGS_PER_SECTION}点を超える')
            if last_was_figure:
                rep.add(f'ARTICLE.md:{i}', '図と図の間に本文がない')
            if num in used:
                rep.add(f'ARTICLE.md:{i}', f'FIG {num:02d} が重複（先出 {used[num]} 行）')
            used[num] = i
            if not (ROOT / path).exists():
                rep.add(f'ARTICLE.md:{i}', f'{path} がない')
            # caption must follow on the next non-empty line
            j = i
            while j < len(lines) and not lines[j].strip():
                j += 1
            cap = CAPTION_LINE.fullmatch(lines[j].strip()) if j < len(lines) else None
            if not cap:
                rep.add(f'ARTICLE.md:{i}', 'キャプション行 *FIG NN｜題* が続いていない')
            else:
                cnum, ctitle = int(cap.group(1)), cap.group(2)
                expected = f'FIG {num:02d}｜{figs[num]["title"]}' if num in figs else None
                if cnum != num:
                    rep.add(f'ARTICLE.md:{j}', f'キャプション番号 {cnum:02d} が図 {num:02d} と異なる')
                if expected and f'FIG {cnum:02d}｜{ctitle}' != expected:
                    rep.add(f'ARTICLE.md:{j}', f'キャプション「{ctitle}」が SVG の題「{figs[num]["title"]}」と異なる')
                if label != f'FIG {cnum:02d}｜{ctitle}':
                    rep.add(f'ARTICLE.md:{i}', f'画像の代替文「{label}」がキャプションと異なる')
            last_was_figure = True
            continue
        if CAPTION_LINE.fullmatch(line):
            continue
        last_was_figure = False
        if section and section != '原典' and not line.startswith('#'):
            for bad, good in FORBIDDEN_TERMS.items():
                if bad in line:
                    rep.add(f'ARTICLE.md:{i}', f'表記「{bad}」→「{good}」')
            if '→' in line:
                rep.add(f'ARTICLE.md:{i}', '本文に「→」を使っている')
    missing = sorted(set(figs) - set(used))
    if missing:
        rep.add('ARTICLE.md', '未使用の図: ' + ', '.join(f'{n:02d}' for n in missing))

# ---- WRITING_RULES.md §1.5 --------------------------------------------------
STYLE_FORBIDDEN = ('重要なのは', '注目すべき', '私たち', 'あなた', '！', '驚くべき', '鮮やか', '見事', '言い換えれば')
CONNECTIVES = ('しかし', 'したがって', 'さらに', 'そして', 'ただし')
BAD_PARAGRAPH_ENDINGS = ('必要がある。', 'できる。', 'である。')
SKIP_SECTIONS = ('原典',)
FULL_NAMES = {  # surname -> full name required at first occurrence (WRITING_RULES §5)
    'マノヴィッチ': 'レフ・マノヴィッチ', 'ヴェルトフ': 'ジガ・ヴェルトフ', 'ダゲール': 'ルイ・ダゲール',
    'バベッジ': 'チャールズ・バベッジ', 'ツーゼ': 'コンラート・ツーゼ', 'アルベルティ': 'レオン・バッティスタ・アルベルティ',
    'エイゼンシュテイン': 'セルゲイ・エイゼンシュテイン', 'ベンヤミン': 'ヴァルター・ベンヤミン', 'コモリ': 'ジャン＝ルイ・コモリ',
    'メリエス': 'ジョルジュ・メリエス', 'ブレヒト': 'ベルトルト・ブレヒト', 'パノフスキー': 'エルヴィン・パノフスキー',
    'セルトー': 'ミシェル・ド・セルトー', 'バザン': 'アンドレ・バザン', 'グリーナウェイ': 'ピーター・グリーナウェイ',
    'ボワシエ': 'ジャン＝ルイ・ボワシエ', 'リプチンスキ': 'ズビグニエフ・リプチンスキ', 'ショー': 'ジェフリー・ショー',
}
LANDING_FORBIDDEN = ('図は', '図で', '図を', '図に')
NIATARU_MAX = 1


def split_sentences(paragraph):
    return [x.strip() for x in re.split(r'(?<=。)', paragraph) if x.strip()]


def check_style(rep):
    lines = (ROOT / 'ARTICLE.md').read_text(encoding='utf-8').splitlines()
    section = None
    first_paragraph = False
    per_section = {}
    for i, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith('## '):
            section = line[3:]
            first_paragraph = True
            per_section = {'つまり': 0, '本稿': 0, 'か。': 0, 'にあたる': 0}
            continue
        if line.startswith('#') or line.startswith('![') or CAPTION_LINE.fullmatch(line):
            continue
        if section is None or section.split('｜')[0] in SKIP_SECTIONS:
            continue
        where = f'ARTICLE.md:{i}'
        sents = split_sentences(line)
        if first_paragraph:
            if sents and sents[0].startswith(('原著第', '本書は', 'ここからは')):
                rep.add(where, f'節頭の一文が案内で始まる: {sents[0][:30]}')
            first_paragraph = False
        for w in STYLE_FORBIDDEN:
            if w in line:
                rep.add(where, f'強調語・感情語・言い換え「{w}」')
        if len(sents) >= 2:
            last = sents[-1]
            if any(len(x) < len(last) for x in sents[:-1]):
                rep.add(where, f'段落末の一文が最短でない（{len(last)}字）: {last[:30]}')
            if last.endswith(BAD_PARAGRAPH_ENDINGS):
                rep.add(where, f'段落末の文末: {last[-12:]}')
            if any(w in last for w in LANDING_FORBIDDEN):
                rep.add(where, f'段落末が図の案内: {last[:30]}')
        ends = [x[-3:] for x in sents]
        for k in range(len(ends) - 2):
            if ends[k] == ends[k + 1] == ends[k + 2]:
                rep.add(where, f'同じ文末「{ends[k]}」が三文続く')
                break
        for x in sents:
            if x.count('、') >= 4:
                rep.add(where, f'読点が{x.count("、")}つ: {x[:30]}')
        if sum(line.count(c) for c in CONNECTIVES) > 1:
            rep.add(where, '接続詞（しかし・したがって・さらに・そして・ただし）が段落に二つ以上')
        if line.count('著者は') > 1:
            rep.add(where, f'「著者は」が段落に{line.count("著者は")}回')
        per_section['つまり'] += line.count('つまり')
        per_section['本稿'] += line.count('本稿')
        per_section['か。'] += line.count('か。')
        per_section['にあたる'] += line.count('にあたる')
        if per_section['にあたる'] == NIATARU_MAX + 1:
            rep.add(where, f'「にあたる」が節に{NIATARU_MAX + 1}回以上')
        if per_section['つまり'] == 2:
            rep.add(where, '「つまり」が節に二回以上')
        if per_section['本稿'] == 3:
            rep.add(where, '「本稿」が節に三回以上')
        if per_section['か。'] == 2:
            rep.add(where, '修辞疑問が節に二つ以上')
    text = (ROOT / 'ARTICLE.md').read_text(encoding='utf-8')
    for surname, full in FULL_NAMES.items():
        pos = text.find(surname)
        if pos == -1:
            continue
        head = len(full) - len(surname)
        if text[pos - head:pos + len(surname)] != full:
            line_no = text.count('\n', 0, pos) + 1
            rep.add(f'ARTICLE.md:{line_no}', f'人名の初出がフルネームでない: {surname}（{full}）')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--quiet', action='store_true')
    args = parser.parse_args()
    rep = Report()
    figs = svg_titles()
    check_figures(rep, figs)
    check_geometry(rep, figs)
    check_readme(rep, figs)
    check_style(rep)
    if not args.quiet:
        for where, msg in rep.items:
            print(f'{where}: {msg}')
    print(f'check_article: {len(figs)} figures, {len(rep)} violation(s)')
    sys.exit(1 if len(rep) else 0)


if __name__ == '__main__':
    main()
