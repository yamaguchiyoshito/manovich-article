"""FIG 36–40: figures added after the necessity review (claudedocs/FIGURE_CANDIDATES.md).

36 脚注とハイパーリンク（第2章）   対立: 主従の木構造と対等の網構造
37 表象とシミュレーション（第2章） 反転: 空間の分離・身体の可動の二軸と VR
38 技術と様式の周期（第4章）       循環: 写実性の基準が様式へ変わる
39 合成画像と社会主義リアリズム    対立: 像が指す時制と現在への定着の二軸
40 体系的空間と集合的空間（第5章） 対立: 空間が先か、対象が先か
"""
from pathlib import Path
from math import sin, cos, pi
from svgkit import SVG, C


def label(s, x, y, txt, size=20, color='muted', anchor='middle', weight='regular'):
    s.text(x, y, txt, size=size, color=color, anchor=anchor, weight=weight)


def person(s, x, y, scale=1, color='ink'):
    s.circle(x, y, 13*scale, fill=color)
    s.path(f'M {x-24*scale} {y+54*scale} Q {x-22*scale} {y+22*scale} {x} {y+22*scale} '
           f'Q {x+22*scale} {y+22*scale} {x+24*scale} {y+54*scale}', stroke=color, fill=color, sw=2)


def scene(s, x, y, w, h):
    """Small landscape used inside frames: sky, sun, two hills."""
    s.rect(x, y, w, h, fill='#deedf7', stroke='none', r=3)
    s.circle(x+w*.78, y+h*.26, min(w, h)*.11, fill='#efc768')
    s.path(f'M{x} {y+h} L{x+w*.36} {y+h*.3} L{x+w*.7} {y+h} Z', fill='#92b3ab', stroke='none')
    s.path(f'M{x+w*.42} {y+h} L{x+w*.74} {y+h*.5} L{x+w} {y+h} Z', fill='#5e8f84', stroke='none')


def solid(s, kind, x, y, size, color='blue'):
    """Three simple objects shared by FIG 40: cube, cylinder, cone."""
    if kind == 'cube':
        d = size*.35
        s.rect(x, y, size, size, fill=f'{color}_bg', stroke=color, r=2)
        s.path(f'M{x} {y} L{x+d} {y-d} L{x+size+d} {y-d} L{x+size} {y} Z', fill='#f7f9fb', stroke=color)
        s.path(f'M{x+size} {y} L{x+size+d} {y-d} L{x+size+d} {y+size-d} L{x+size} {y+size} Z', fill='#d5dfe7', stroke=color)
    elif kind == 'cylinder':
        rx, ry = size*.5, size*.18
        s.rect(x, y, size, size, fill=f'{color}_bg', stroke='none', r=0)
        s.line(x, y, x, y+size, color=color)
        s.line(x+size, y, x+size, y+size, color=color)
        s.path(f'M{x} {y+size} A{rx} {ry} 0 0 0 {x+size} {y+size}', stroke=color, fill=f'{color}_bg')
        s.ellipse(x+rx, y, rx, ry, fill='#f7f9fb', stroke=color)
    elif kind == 'cone':
        s.path(f'M{x} {y+size} L{x+size*.5} {y} L{x+size} {y+size} Z', fill=f'{color}_bg', stroke=color)
        s.ellipse(x+size*.5, y+size, size*.5, size*.16, fill='#d5dfe7', stroke=color)


# ---------------------------------------------------------------- FIG 36
def fig36(out):
    s = SVG(36, '脚注とハイパーリンクの結合構造',
            '主従の階層と、対等な結合では、テキストの関係が異なる。', height=760)
    # left: footnotes as a tree
    s.rect(36, 160, 470, 470, fill='paper', stroke='line', r=16)
    label(s, 271, 198, '脚注・注釈｜主従の階層', size=24, color='amber', weight='bold')
    s.box(166, 240, 210, 70, '本文', accent='amber', title_size=24)
    s.line(271, 310, 271, 360, color='amber', sw=2)
    s.line(181, 360, 361, 360, color='amber', sw=2)
    s.line(181, 360, 181, 408, color='amber', sw=2, arrow=True)
    s.line(361, 360, 361, 408, color='amber', sw=2, arrow=True)
    s.box(106, 410, 150, 60, '注 1', accent='amber', title_size=22)
    s.box(286, 410, 150, 60, '注 2', accent='amber', title_size=22)
    label(s, 271, 530, '注は本文に従属し、本文を離れて読まれない', size=20)
    label(s, 271, 562, '一方向の参照、上下の関係', size=18)
    # right: hyperlinks as a network of equals
    s.rect(534, 160, 470, 470, fill='paper', stroke='line', r=16)
    label(s, 769, 198, 'ハイパーリンク｜対等な結合', size=24, color='blue', weight='bold')
    cx, cy, r = 769, 390, 118
    pts = []
    for k in range(5):
        a = -pi/2 + k*2*pi/5
        pts.append((cx + r*cos(a), cy + r*sin(a)))
    for i, j in [(0, 1), (0, 2), (1, 3), (2, 4), (3, 4), (1, 4), (0, 3)]:
        (x1, y1), (x2, y2) = pts[i], pts[j]
        s.line(x1, y1, x2, y2, color='blue', sw=2, arrow=True, start_arrow=True)
    for k, (x, y) in enumerate(pts):
        s.circle(x, y, 38, fill='blue_bg', stroke='blue', sw=2)
        label(s, x, y-5, 'テキスト', size=18, color='ink')
        label(s, x, y+19, 'ABCDE'[k], size=20, color='blue', weight='bold')
    label(s, 769, 562, 'どの節点も優位に立たず、どこからでも結べる', size=20)
    label(s, 520, 672, 'ページは継承されるが、ハイパーリンクは書物の伝統にほぼ先例がない。', size=22, color='ink')
    s.footer('原著の図式化｜「Printed Word」の節の対比。ハイパーリンクを脚注の子孫とみなす系譜を原著は退ける。')
    return s.save(out)


# ---------------------------------------------------------------- FIG 37
def fig37(out):
    s = SVG(37, '表象の伝統とシミュレーションの伝統',
            '空間の分離と身体の可動という二軸で、VRの位置を示す。', height=920)
    label(s, 590, 178, '像の空間と観る者の空間', size=20)
    label(s, 380, 214, '枠で分離（尺度が異なる）', size=22, color='ink', weight='bold')
    label(s, 800, 214, '連続（同じ尺度）', size=22, color='ink', weight='bold')
    label(s, 100, 392, '観る者の身体', size=18)
    label(s, 100, 420, '静止', size=22, color='ink', weight='bold')
    label(s, 100, 700, '移動', size=22, color='ink', weight='bold')
    # top-left: representation
    s.rect(180, 240, 400, 330, fill='blue_bg', stroke='blue', r=14)
    label(s, 380, 283, '表象の伝統', size=24, color='blue', weight='bold')
    label(s, 380, 312, '絵画・映画・コンピュータ画面', size=18)
    s.rect(300, 338, 180, 120, fill='#efc768', stroke='#bb7c22', r=4, sw=2)
    scene(s, 312, 350, 156, 96)
    person(s, 250, 372, .9, 'amber')
    label(s, 380, 500, '枠が二つの空間を分け、', size=18, color='ink')
    label(s, 380, 526, '観る者は枠の前に留まる', size=18, color='ink')
    # top-right: VR
    s.rect(600, 240, 400, 330, fill='purple_bg', stroke='purple', r=14)
    label(s, 800, 283, '仮想現実（VR）', size=24, color='purple', weight='bold')
    label(s, 800, 312, '像の空間は連続するが、身体は装置に繋がれる', size=18)
    person(s, 760, 372, .9, 'purple')
    s.rect(736, 362, 48, 20, fill='purple', stroke='none', r=5)
    s.path('M 784 420 C 840 420 860 400 892 400', stroke='purple', sw=2.5, dash='6 5')
    s.rect(892, 380, 64, 40, fill='paper', stroke='purple', r=6, sw=2)
    label(s, 924, 406, '装置', size=18, color='purple')
    label(s, 800, 500, '動くことを求められながら、', size=18, color='ink')
    label(s, 800, 526, '装置から数歩の範囲に留まる', size=18, color='ink')
    s.line(800, 572, 800, 600, color='purple', sw=2, dash='5 5', arrow=True)
    # bottom-left: empty quadrant
    s.rect(180, 590, 400, 250, fill='paper', stroke='line', r=14, dash='8 6')
    label(s, 380, 705, '枠の前では動く理由がない', size=20)
    label(s, 380, 735, '観る者は枠の向こうへ入れない', size=18)
    # bottom-right: simulation
    s.rect(600, 590, 400, 250, fill='teal_bg', stroke='teal', r=14)
    label(s, 800, 633, 'シミュレーションの伝統', size=24, color='teal', weight='bold')
    label(s, 800, 662, 'フレスコ・モザイク・パノラマ', size=18)
    s.path('M 680 745 A 120 45 0 0 1 920 745', stroke='teal', fill='#e7f4f0', sw=2.5)
    s.path('M 680 745 A 120 45 0 0 0 920 745', stroke='teal', fill='none', sw=1.5, dash='4 4')
    person(s, 800, 700, .75, 'teal')
    s.line(770, 776, 740, 776, color='teal', sw=2, arrow=True)
    s.line(830, 776, 860, 776, color='teal', sw=2, arrow=True)
    label(s, 800, 822, '像と観る者が同じ空間を共有し、観る者は動ける', size=18, color='ink')
    s.footer('原著の図式化｜表象とシミュレーションの節の二軸を整理した。VRは両伝統の間に落ちる。')
    return s.save(out)


# ---------------------------------------------------------------- FIG 38
def fig38(out):
    s = SVG(38, '写実性の基準が様式へ変わる周期',
            '新技術は「より現実的」と受け取られ、やがて様式になる。', height=900)
    s.box(400, 180, 240, 90, '01　新技術の導入', '音・色・陰影・質感', accent='blue', title_size=22)
    s.box(700, 380, 250, 100, '02　「より現実的」', '前の像の非現実性が露呈する', accent='teal', title_size=22)
    s.box(380, 600, 280, 100, '03　様式として認識', '慣習化し、選択肢の一つになる', accent='amber', title_size=22)
    s.box(90, 380, 250, 100, '04　次の技術へ', '同じ周期が繰り返される', accent='purple', title_size=22)
    s.path('M 640 225 Q 825 225 825 378', stroke='line', sw=2.5, arrow=True)
    s.path('M 825 480 Q 825 650 662 650', stroke='line', sw=2.5, arrow=True)
    s.path('M 380 650 Q 215 650 215 482', stroke='line', sw=2.5, arrow=True)
    s.path('M 215 380 Q 215 225 398 225', stroke='line', sw=2.5, arrow=True)
    label(s, 520, 430, '写実性は固定した', size=22, color='ink', weight='bold')
    label(s, 520, 462, '基準ではない', size=22, color='ink', weight='bold')
    label(s, 520, 500, '前の像との比較で決まる', size=18)
    label(s, 520, 760, '映画：音、パンクロマティックフィルム、色の導入が同じ周期をたどった', size=20)
    label(s, 520, 792, 'CG：陰影、質感、モーションブラーが写実の印から様式へ変わった', size=20)
    s.footer('原著の図式化｜コモリを引く映画の議論をCGに適用した第4章の周期。段の数は説明用。')
    return s.save(out)


# ---------------------------------------------------------------- FIG 39
def fig39(out):
    s = SVG(39, '合成画像と社会主義リアリズム',
            '像が指す時制と、現在の現実への定着で四者を比べる。', height=900)
    s.rect(200, 180, 780, 520, fill='bg', stroke='line', r=8)
    s.line(200, 700, 985, 700, color='muted', sw=2, arrow=True)
    s.line(200, 700, 200, 172, color='muted', sw=2, arrow=True)
    label(s, 240, 730, '過去', size=18)
    label(s, 940, 730, '未来', size=18)
    label(s, 590, 775, '像が指す時制', size=20)
    label(s, 110, 250, '定着する', size=18)
    label(s, 110, 640, '定着しない', size=18)
    label(s, 110, 430, '現在の現実', size=20)
    label(s, 110, 456, 'への定着', size=20)
    s.box(240, 220, 230, 90, '伝統的な写真', '過去の出来事の痕跡', accent='blue', title_size=22)
    s.box(700, 220, 260, 100, '社会主義リアリズム', '見慣れた現在に未来を重ねる', accent='amber', title_size=22)
    s.box(700, 390, 260, 70, 'ジュラシック・パーク', '', accent='purple', title_size=22)
    label(s, 830, 355, '同じ重ね合わせ', size=18, color='amber')
    s.line(830, 322, 830, 388, color='amber', sw=2, dash='4 4')
    s.box(465, 570, 240, 90, 'SF', '現在の特徴を持ち込まない', accent='blue', title_size=22)
    s.box(735, 570, 235, 100, '合成画像', 'ノイズのない未来の視覚', accent='purple', title_size=22)
    s.line(852, 570, 852, 462, color='purple', sw=2.5, arrow=True)
    label(s, 838, 505, '劣化処理', size=18, color='purple', anchor='end')
    label(s, 838, 530, '解像度・輪郭・ノイズ', size=18, color='purple', anchor='end')
    label(s, 590, 830, '合成画像は劣った写真ではなく、未来の視覚を現在の映画の質感に合わせて劣化させた像である。', size=20, color='ink')
    s.footer('原著の図式化｜ジュラシック・パークと社会主義リアリズムの節の二軸を整理した。位置は概念的である。')
    return s.save(out)


# ---------------------------------------------------------------- FIG 40
def fig40(out):
    s = SVG(40, '体系的空間と集合的空間',
            '空間が対象を包むか、対象の集まりがあるだけか。', height=820)
    # left: systematic space with perspective floor
    s.rect(36, 170, 470, 470, fill='paper', stroke='line', r=16)
    label(s, 271, 208, '体系的空間｜ルネサンス遠近法', size=24, color='blue', weight='bold')
    vx, vy = 271, 300
    s.rect(70, 240, 402, 290, fill='#f7f9fb', stroke='line', r=4)
    for k in range(9):
        bx = 70 + k*402/8
        s.line(bx, 530, vx, vy, color='#d5dfe7', sw=1)
    for k in range(1, 6):
        t = 1 - (1 - k/6)**2
        yy = vy + (530 - vy)*t
        xl = vx + (70 - vx)*t
        xr = vx + (472 - vx)*t
        s.line(xl, yy, xr, yy, color='#d5dfe7', sw=1)
    s.line(70, vy, 472, vy, color='line', sw=1.5)
    solid(s, 'cube', 120, 440, 70, 'blue')
    solid(s, 'cylinder', 300, 395, 46, 'blue')
    solid(s, 'cone', 230, 330, 26, 'blue')
    label(s, 271, 572, '空間が対象に先立ち、連続した媒質をなす', size=20, color='ink')
    label(s, 271, 602, '対象の大きさと位置は、同じ空間の中で決まる', size=18)
    # right: aggregate space
    s.rect(534, 170, 470, 470, fill='paper', stroke='line', r=16)
    label(s, 769, 208, '集合的空間｜対象の集まり', size=24, color='teal', weight='bold')
    s.rect(568, 240, 402, 290, fill='#f7f9fb', stroke='line', r=4, dash='6 5')
    solid(s, 'cube', 600, 300, 60, 'teal')
    solid(s, 'cylinder', 740, 420, 60, 'teal')
    solid(s, 'cone', 880, 290, 60, 'teal')
    solid(s, 'cube', 860, 440, 60, 'teal')
    solid(s, 'cone', 650, 450, 60, 'teal')
    label(s, 769, 572, '対象の集合があるだけで、対象の間に空間がない', size=20, color='ink')
    label(s, 769, 602, 'ギリシア美術、3Dゲームの世界、Webに共通する', size=18)
    label(s, 520, 690, 'どちらも「空間」と呼ばれるが、対象と空間の先後が逆である。', size=22, color='ink')
    s.footer('原著の図式化｜パノフスキーの区別を「Computer Space」の節が適用した。図像は説明用。')
    return s.save(out)


def generate_all(out_dir):
    for fn in (fig36, fig37, fig38, fig39, fig40):
        fn(out_dir)


if __name__ == '__main__':
    import sys
    generate_all(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]/'sources/svg')
