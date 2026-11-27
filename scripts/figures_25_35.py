"""Individually composed diagrams 25–35.

The icon primitives share a visual vocabulary; every figure retains its own
topology, time axis, layering and concrete visual examples.
"""
from pathlib import Path
from svgkit import SVG, C


def person(s, x, y, scale=1, color='ink'):
    s.circle(x, y, 13*scale, fill=color)
    s.path(f'M {x-24*scale} {y+54*scale} Q {x-22*scale} {y+22*scale} {x} {y+22*scale} Q {x+22*scale} {y+22*scale} {x+24*scale} {y+54*scale}', stroke=color, fill=color, sw=2)


def camera(s, x, y, scale=1, color='blue'):
    s.circle(x+29*scale,y+22*scale,23*scale,fill=f'{color}_bg',stroke=color,sw=2)
    s.circle(x+82*scale,y+22*scale,23*scale,fill=f'{color}_bg',stroke=color,sw=2)
    for cx in (x+29*scale,x+82*scale):
        s.circle(cx,y+22*scale,8*scale,fill=color)
    s.rect(x,y+47*scale,112*scale,66*scale,fill=f'{color}_bg',stroke=color,r=8*scale,sw=2)
    s.path(f'M {x+112*scale} {y+62*scale} L {x+148*scale} {y+48*scale} V {y+112*scale} L {x+112*scale} {y+98*scale} Z',stroke=color,fill=f'{color}_bg',sw=2)
    s.line(x+57*scale,y+113*scale,x+57*scale,y+145*scale,color=color,sw=3)
    s.line(x+57*scale,y+128*scale,x+29*scale,y+156*scale,color=color,sw=3)
    s.line(x+57*scale,y+128*scale,x+85*scale,y+156*scale,color=color,sw=3)


def eye(s, x, y, scale=1, color='blue'):
    s.path(f'M {x-43*scale} {y} Q {x} {y-35*scale} {x+43*scale} {y} Q {x} {y+35*scale} {x-43*scale} {y} Z',stroke=color,fill='paper',sw=2)
    s.circle(x,y,14*scale,fill=color)
    s.circle(x+4*scale,y-4*scale,4*scale,fill='paper')


def brush(s,x,y,scale=1,color='teal'):
    s.path(f'M {x+5*scale} {y+92*scale} L {x+72*scale} {y+4*scale} Q {x+80*scale} {y-4*scale} {x+88*scale} {y+4*scale} Q {x+94*scale} {y+11*scale} {x+86*scale} {y+20*scale} L {x+22*scale} {y+106*scale} Z',stroke=color,fill=f'{color}_bg',sw=2)
    s.path(f'M {x+5*scale} {y+92*scale} Q {x-20*scale} {y+103*scale} {x-20*scale} {y+133*scale} Q {x+6*scale} {y+132*scale} {x+22*scale} {y+106*scale} Z',stroke=color,fill=color,sw=2)
    s.line(x+5*scale,y+90*scale,x+25*scale,y+106*scale,color=color,sw=4)


def sliders(s,x,y,w=92,h=68,color='blue'):
    for i,ratio in enumerate((.28,.73,.45)):
        yy=y+i*h/2
        s.line(x,yy,x+w,yy,color=color,sw=3)
        s.rect(x+w*ratio-6,yy-10,12,20,fill='paper',stroke=color,r=3,sw=2)


def cube(s,x,y,size=64,color='purple'):
    a=size/2
    s.path(f'M {x} {y+a/2} L {x+a} {y} L {x+size} {y+a/2} L {x+size} {y+size} L {x+a} {y+size+a/2} L {x} {y+size} Z',fill=f'{color}_bg',stroke=color,sw=2)
    s.polyline([(x,y+a/2),(x+a,y+a),(x+size,y+a/2)],color=color,sw=2)
    s.line(x+a,y+a,x+a,y+size+a/2,color=color,sw=2)


def landscape(s,x,y,w,h):
    s.rect(x,y,w,h,fill='blue_bg',stroke='line',r=6)
    s.circle(x+w*.77,y+h*.28,min(w,h)*.13,fill='amber')
    s.path(f'M {x} {y+h} L {x+w*.35} {y+h*.26} L {x+w*.69} {y+h} Z',fill='teal_bg',stroke='teal',sw=1.5)
    s.path(f'M {x+w*.39} {y+h} L {x+w*.73} {y+h*.47} L {x+w} {y+h} Z',fill='teal',stroke='none',opacity=.68)


def remote_robot(s,x,y,scale=1):
    s.rect(x,y+77*scale,115*scale,18*scale,fill='muted',stroke='none',r=3)
    s.rect(x+10*scale,y+46*scale,34*scale,31*scale,fill='blue_bg',stroke='blue',r=4,sw=2)
    joints=[(x+27*scale,y+46*scale),(x+62*scale,y+13*scale),(x+89*scale,y+40*scale)]
    s.polyline(joints,color='blue',sw=9*scale)
    for a,b in joints:s.circle(a,b,7*scale,fill='paper',stroke='blue',sw=2)
    s.line(x+89*scale,y+40*scale,x+89*scale,y+56*scale,color='blue',sw=5)
    s.path(f'M {x+79*scale} {y+65*scale} V {y+56*scale} H {x+99*scale} V {y+65*scale}',stroke='blue',sw=3)
    s.rect(x+77*scale,y+68*scale,24*scale,9*scale,fill='amber_bg',stroke='amber',r=1)


def fig25(out):
    s=SVG(25,'ソフトウェアと社会の相互変換','文化的実践が機能になり、その機能が認識と行為に戻る。',height=730)
    s.rect(265,160,510,170,fill='amber_bg',stroke='amber',r=16,sw=2)
    s.text(520,196,'社会的・文化的実践',size=27,weight='bold',anchor='middle')
    for cx,label in [(350,'価値観'),(520,'制度'),(690,'行為')]:
        person(s,cx,236,.52,'amber')
        s.text(cx,310,label,size=20,anchor='middle')
    s.rect(265,460,510,170,fill='blue_bg',stroke='blue',r=16,sw=2)
    s.text(520,499,'ソフトウェア',size=27,weight='bold',anchor='middle')
    for j,label in enumerate(('操作','データ構造','規則')):
        x=288+j*161
        s.rect(x,526,142,74,fill='paper',stroke='blue',r=8)
        s.text(x+71,572,label,size=20,anchor='middle')
    s.path('M 265 240 C 132 240 132 545 265 545',stroke='amber',sw=3,arrow=True)
    s.path('M 775 545 C 908 545 908 240 775 240',stroke='blue',sw=3,arrow=True)
    s.rect(42,346,230,79,fill='paper',stroke='none',r=8)
    s.text(157,372,'実践を機能として',size=22,anchor='middle',color='amber')
    s.text(157,404,'実装する',size=22,anchor='middle',color='amber')
    s.rect(768,346,230,79,fill='paper',stroke='none',r=8)
    s.text(883,372,'操作を思考様式として',size=20,anchor='middle',color='blue')
    s.text(883,404,'獲得する',size=22,anchor='middle',color='blue')
    s.text(520,390,'検索・タグ付け・ランキング',size=22,anchor='middle',color='muted')
    s.text(520,423,'技術と文化が循環して変わる',size=20,anchor='middle',color='muted')
    s.footer('理論的拡張｜トランスコーディングを社会的実践へ展開した模式図。矢印は相互の影響を表す。')
    s.save(out)


def fig26(out):
    s=SVG(26,'テレアクション','映像の受信に、遠隔地への命令と状態の再取得が加わる。',height=830)
    s.rect(42,153,956,235,fill='bg',stroke='line',r=16)
    s.text(68,190,'映像の受信',size=24,weight='bold')
    remote_robot(s,99,224,.9)
    s.text(153,352,'遠隔地の現実',size=20,anchor='middle')
    landscape(s,430,223,180,106)
    person(s,868,245,.92,'blue')
    s.text(868,352,'観察者',size=20,anchor='middle')
    s.line(242,274,410,274,color='blue',sw=3,arrow=True)
    s.line(630,274,810,274,color='blue',sw=3,arrow=True)
    s.text(325,252,'映像を伝送',size=18,anchor='middle',color='blue')
    s.text(720,252,'見る',size=18,anchor='middle',color='blue')
    s.rect(42,420,956,322,fill='teal_bg',stroke='teal',r=16)
    s.text(68,459,'テレアクション',size=24,weight='bold')
    remote_robot(s,99,517,.9)
    s.text(153,644,'遠隔地の状態・機器',size=20,anchor='middle')
    landscape(s,430,505,180,105)
    s.rect(430,613,180,38,fill='paper',stroke='teal',r=5)
    for j in range(3):s.rect(448+j*51,624,37,15,fill='teal_bg',stroke='teal',r=3)
    person(s,868,535,.92,'teal')
    s.text(868,644,'行為者',size=20,anchor='middle')
    s.line(242,543,410,543,color='blue',sw=3,arrow=True)
    s.line(630,543,810,543,color='blue',sw=3,arrow=True)
    s.text(325,522,'状態の取得',size=18,anchor='middle',color='blue')
    s.text(720,522,'確認・判断',size=18,anchor='middle',color='blue')
    s.path('M 868 666 V 704 H 153 V 666',stroke='teal',sw=3,arrow=True)
    s.rect(361,687,318,32,fill='teal_bg',stroke='none',r=0)
    s.text(520,710,'操作・命令を送り返す',size=22,anchor='middle',color='teal',weight='bold')
    s.footer('原著の図式化｜上段は映像の伝達、下段は認識と介入のフィードバックを示す。')
    s.save(out)


def fig27(out):
    s=SVG(27,'イリュージョンとインタラクションの交替','表象世界を経験する状態と、操作を意識する状態が交替する。',height=730)
    s.text(66,184,'経験の状態',size=18,color='muted')
    s.rect(375,208,126,350,fill='amber_bg',stroke='none',r=5)
    s.rect(754,208,126,350,fill='amber_bg',stroke='none',r=5)
    s.line(158,211,158,564,color='muted',sw=2)
    s.line(158,564,983,564,color='muted',sw=2,arrow=True)
    s.line(160,274,970,274,color='line',dash='6 7',sw=1.5)
    s.line(160,490,970,490,color='line',dash='6 7',sw=1.5)
    s.text(125,281,'没入',size=24,anchor='end')
    s.text(125,497,'操作',size=24,anchor='end')
    s.path('M 170 274 H 320 C 350 274 365 295 382 377 C 397 465 412 490 440 490 H 465 C 487 490 500 450 516 373 C 532 294 543 274 565 274 H 700 C 732 274 743 309 760 386 C 777 468 790 490 815 490 H 843 C 865 490 879 454 896 374 C 913 294 929 274 967 274',stroke='teal',sw=5)
    s.text(265,236,'場面を経験',size=20,anchor='middle',color='teal')
    s.text(622,236,'世界へ戻る',size=20,anchor='middle',color='teal')
    s.text(438,350,'メニュー',size=18,anchor='middle',color='amber')
    s.text(438,379,'を選ぶ',size=18,anchor='middle',color='amber')
    s.text(817,350,'次の行為',size=18,anchor='middle',color='amber')
    s.text(817,379,'を決める',size=18,anchor='middle',color='amber')
    s.text(438,601,'操作が意識に現れる',size=20,anchor='middle',color='amber')
    s.text(817,601,'操作が意識に現れる',size=20,anchor='middle',color='amber')
    s.text(974,635,'時間',size=18,anchor='end',color='muted')
    s.footer('原著の図式化｜経験の交替を説明する概念図であり、没入度の実測データではない。')
    s.save(out)


def fig28(out):
    s=SVG(28,'キノ・アイからキノ・ブラシへ','カメラによる認識と、画像を直接構築する操作。',height=930)
    s.rect(76,157,888,210,fill='blue_bg',stroke='blue',r=16)
    camera(s,113,190,.75)
    eye(s,302,259,.85)
    s.text(400,224,'キノ・アイ（映画眼）',size=27,weight='bold',color='blue')
    s.text(400,267,'カメラと編集によって',size=22)
    s.text(400,303,'人間の知覚を超える現実認識を構築する',size=22)
    s.line(520,367,520,407,color='muted',sw=2.5,arrow=True)
    titles=['実写撮影','描画','CG','画像処理']
    accents=['blue','teal','purple','amber']
    for j,(title,accent) in enumerate(zip(titles,accents)):
        x=48+j*248
        s.rect(x,424,200,145,fill=f'{accent}_bg',stroke=accent,r=12)
        if j==0:
            landscape(s,x+40,442,120,65)
        elif j==1:
            s.rect(x+41,441,117,67,fill='paper',stroke='teal',r=4)
            brush(s,x+88,445,.47,'teal')
        elif j==2:
            cube(s,x+70,437,63,'purple')
        else:
            sliders(s,x+48,452,104,42,'amber')
        s.text(x+100,549,title,size=24,weight='bold',anchor='middle')
        s.line(x+100,569,x+100,603,color='line',sw=2)
    s.line(148,603,892,603,color='line',sw=2)
    s.line(520,603,520,646,color='line',sw=2,arrow=True)
    s.text(548,632,'同じ編集環境で扱える素材へ',size=18,color='muted')
    s.rect(76,660,888,173,fill='teal_bg',stroke='teal',r=16)
    s.rect(108,682,197,126,fill='paper',stroke='teal',r=7)
    s.path('M 121 781 Q 167 723 213 751 Q 247 778 291 719',stroke='purple',sw=10)
    s.path('M 125 793 Q 166 762 209 779 Q 252 794 283 763',stroke='amber',sw=8)
    brush(s,213,688,.7,'teal')
    s.text(365,710,'キノ・ブラシ（映画筆）',size=27,weight='bold',color='teal')
    s.text(365,753,'撮影・描画・合成・アニメーションを統合',size=22)
    s.text(365,791,'時間の中で変化する画像を構築する',size=22)
    s.footer('原著の図式化｜撮影が消えるのではなく、撮影された像も編集・描画可能な素材になる。')
    s.save(out)


def fig29(out):
    s=SVG(29,'ループが時間的な展開を構成する','反復単位を繰り返し、その上に別の変化を重ねる。',height=900)
    colors=['blue','teal','amber','purple']
    s.text(64,214,'一つの反復単位',size=22,weight='bold')
    for i,label in enumerate('ABCD'):
        x=380+i*110
        s.rect(x,173,94,70,fill=f'{colors[i]}_bg',stroke=colors[i],r=7,sw=2)
        s.text(x+47,218,label,size=27,weight='bold',anchor='middle',color=colors[i])
    s.path('M 813 204 C 871 151 335 151 376 204',stroke='muted',sw=2,dash='6 5',arrow=True)
    s.text(912,211,'循環',size=18,color='muted',anchor='middle')
    s.text(64,291,'反復回数',size=20,color='muted')
    for row,count in enumerate((2,3,4,6)):
        yy=311+row*75
        s.text(127,yy+31,f'{count} 回',size=22,anchor='end')
        for k in range(count*4):
            x=185+k*32
            color=colors[k%4]
            s.rect(x,yy,30,46,fill=f'{color}_bg',stroke=color,r=3)
            s.text(x+15,yy+30,'ABCD'[k%4],size=18,anchor='middle',color=color,weight='bold')
        for k in range(count):
            s.line(187+k*128,yy+54,309+k*128,yy+54,color='muted',sw=1.2)
    s.rect(48,654,944,142,fill='bg',stroke='line',r=12)
    s.text(72,687,'別の変化軸',size=22,weight='bold')
    s.text(72,721,'音色・和音・',size=18,color='muted')
    s.text(72,751,'レイヤー・密度',size=18,color='muted')
    s.line(267,758,960,758,color='line',sw=1.5,arrow=True)
    s.path('M 275 746 C 360 744 383 711 444 720 C 519 732 542 671 618 692 C 698 714 748 726 803 689 C 858 661 900 687 950 673',stroke='teal',sw=3.5)
    s.text(624,782,'反復とは異なる速度で変化させる',size=18,anchor='middle',color='teal')
    s.footer('原著の図式化｜ABCD の各ブロックは同じ時間幅。下段の曲線は変化を説明する模式図である。')
    s.save(out)


def fig30(out):
    s=SVG(30,'映画的構成とグラフィック的構成の統合','時間・視点・運動と、配置・文字・図形を一つの画面で組織する。',height=830)
    s.rect(48,155,446,177,fill='blue_bg',stroke='blue',r=14)
    s.rect(546,155,446,177,fill='amber_bg',stroke='amber',r=14)
    s.text(271,193,'映画的構成',size=24,weight='bold',anchor='middle',color='blue')
    s.text(769,193,'グラフィック的構成',size=24,weight='bold',anchor='middle',color='amber')
    for j in range(4):
        x=81+j*96
        s.rect(x,218,80,54,fill='paper',stroke='blue',r=3)
        s.circle(x+22+j*10,245,11,fill='blue',opacity=.75)
        for offset in (6,69):s.rect(x+offset,222,6,7,fill='blue',stroke='none',r=0)
    s.text(271,307,'時間・視点・運動',size=22,anchor='middle')
    s.rect(585,219,104,57,fill='paper',stroke='amber',r=3)
    s.text(637,254,'Aa',size=27,weight='bold',anchor='middle',color='amber')
    s.rect(709,219,104,57,fill='paper',stroke='amber',r=3)
    for i in range(3):s.line(724,233+i*13,798-i*11,233+i*13,color='amber',sw=3)
    for i,h in enumerate((20,44,32)):s.rect(841+i*31,275-h,20,h,fill='amber',stroke='none',r=2)
    s.text(769,307,'配置・文字・図形',size=22,anchor='middle')
    s.path('M 271 332 V 362 L 520 399',stroke='blue',sw=2.5,arrow=True)
    s.path('M 769 332 V 362 L 520 399',stroke='amber',sw=2.5,arrow=True)
    s.rect(78,423,884,303,fill='bg',stroke='ink',r=13,sw=2)
    s.rect(78,423,884,28,fill='ink',stroke='none',r=9)
    for j in range(3):s.circle(97+j*15,437,4,fill='paper',opacity=.65)
    landscape(s,95,467,430,241)
    s.circle(310,586,44,fill='ink',opacity=.65)
    s.path('M 299 563 L 334 586 L 299 609 Z',fill='paper',stroke='none')
    s.text(554,502,'MOVING IMAGE',size=27,weight='bold')
    s.text(554,539,'映像と情報の同時提示',size=20,color='muted')
    s.line(554,559,925,559,color='line',sw=3)
    s.line(554,577,866,577,color='line',sw=3)
    for j,h in enumerate((35,65,49,87,61,99)):
        s.rect(572+j*57,694-h,34,h,fill='teal',stroke='none',r=3,opacity=.8)
    s.line(555,697,931,697,color='muted',sw=1.5)
    s.text(520,763,'映画の技法が、文化的情報を構成するコードとなる',size=22,weight='bold',anchor='middle')
    s.footer('原著の図式化｜原著の節「Cinegratography」を基にした画面の模式図。')
    s.save(out)


def fig31(out):
    s=SVG(31,'文化形式の発明・実装・一般化','表現上の発見が、次の創作を支える環境へ変わる。',height=940)
    stages=[('表現上の発明','新しい反復・切断・重ね合わせを試す','amber'),('技法の形式化','表現方法を手順・条件として記述する','blue'),('技術への実装','装置やソフトウェアの機能にする','purple'),('技法の一般化','多くの人が日常的な制作に使う','teal'),('新しい文化形式の成立','標準化された技法を組み替える','teal')]
    for j,(title,sub,color) in enumerate(stages):
        y=155+j*135
        s.rect(190,y,774,111,fill=f'{color}_bg',stroke=color,r=12)
        s.circle(237,y+55,25,fill=color)
        s.text(237,y+63,f'{j+1:02d}',size=22,weight='bold',color='paper',anchor='middle')
        s.text(292,y+43,title,size=24,weight='bold')
        s.text(292,y+81,sub,size=22,color='muted')
        if j<4:s.line(576,y+112,576,y+133,color='line',sw=2,arrow=True)
    s.path('M 190 752 H 103 V 210 H 183',stroke='teal',sw=2.5,dash='7 5',arrow=True)
    s.rect(48,398,112,142,fill='paper',stroke='none',r=6)
    s.text(104,427,'次の',size=22,anchor='middle',color='teal')
    s.text(104,463,'発明へ',size=22,anchor='middle',color='teal')
    s.text(104,499,'つながる',size=20,anchor='middle',color='teal')
    s.text(577,850,'技法が環境になり、環境が新しい技法を可能にする',size=22,anchor='middle',color='teal',weight='bold')
    s.footer('理論的拡張｜文化史を分析するための仮説的モデル。すべての技法が同じ順序を進むわけではない。')
    s.save(out)


def fig32(out):
    s=SVG(32,'技術が美学へと変換される過程','制約や特性が表現として選ばれ、再び機能になる。',height=920)
    rows=[('技術的制約・特性','録音容量・帯域・画素数・処理能力','blue'),('制作上の判断','省略・反復・歪み・断片化','muted'),('知覚される特徴','音質・質感・リズム・構造','amber'),('美学としての定着','ジャンル・様式・表現上の規範','teal')]
    for j,(title,sub,color) in enumerate(rows):
        y=157+j*136
        fill=f'{color}_bg' if f'{color}_bg' in C else 'bg'
        s.rect(90,y,708,106,fill=fill,stroke=color,r=12)
        s.text(124,y+42,title,size=24,weight='bold')
        s.text(124,y+79,sub,size=22,color='muted')
        if j<3:s.line(444,y+107,444,y+134,color='line',sw=2,arrow=True)
    s.path('M 798 620 H 889 V 209 H 805',stroke='teal',sw=3,arrow=True)
    s.rect(817,346,183,141,fill='paper',stroke='none',r=8)
    s.text(908,378,'成立した美学を',size=22,anchor='middle',color='teal')
    s.text(908,415,'新しい機能へ',size=22,anchor='middle',color='teal')
    s.text(908,452,'再実装する',size=22,anchor='middle',color='teal')
    s.rect(47,720,946,112,fill='bg',stroke='line',r=10)
    s.text(71,753,'例：テープの速度変動',size=20,weight='bold')
    s.text(72,797,'録音の揺れ',size=22,color='blue')
    s.line(228,790,306,790,color='line',arrow=True)
    s.text(330,797,'不安定な音程を選ぶ',size=22,color='amber')
    s.line(593,790,669,790,color='line',arrow=True)
    s.text(694,797,'揺れを加える機能',size=22,color='teal')
    s.footer('理論的拡張｜技術的な特性が美学になるかどうかは、制作上の判断や文化的評価に依存する。')
    s.save(out)


def fig33(out):
    s=SVG(33,'技術の進歩による過去の表現の回帰','一度は後景に退いた形式が、新しい条件で再浮上する。',height=770)
    s.text(73,181,'相対的な存在感',size=20,color='muted')
    s.line(124,591,124,210,color='muted',sw=2,arrow=True)
    s.line(124,591,982,591,color='muted',sw=2,arrow=True)
    s.text(975,628,'歴史的時間',size=20,anchor='end',color='muted')
    s.path('M 145 522 C 206 422 229 306 292 310 C 366 313 397 494 484 538 C 557 573 669 559 738 483 C 815 398 859 293 950 234',stroke='teal',sw=5)
    s.path('M 145 561 C 267 563 326 540 397 486 C 466 433 529 265 616 237 C 724 197 812 343 951 384',stroke='blue',sw=4)
    s.path('M 292 300 C 477 139 733 149 941 225',stroke='teal',sw=2.5,dash='7 6',arrow=True)
    s.circle(292,310,7,fill='paper',stroke='teal',sw=3)
    s.circle(616,237,7,fill='paper',stroke='blue',sw=3)
    s.circle(950,234,7,fill='paper',stroke='teal',sw=3)
    s.text(271,235,'初期の表現形式',size=22,anchor='middle',color='teal',weight='bold')
    s.text(647,306,'別の形式が',size=22,anchor='middle',color='blue')
    s.text(647,338,'制度化される',size=22,anchor='middle',color='blue')
    s.text(878,475,'新技術による',size=22,anchor='middle',color='teal')
    s.text(878,511,'再浮上',size=22,anchor='middle',color='teal',weight='bold')
    s.line(182,673,241,673,color='teal',sw=5)
    s.text(259,680,'初期の表現形式',size=20)
    s.line(548,673,607,673,color='blue',sw=4)
    s.text(625,680,'後から制度化された形式',size=20)
    s.footer('理論的拡張｜曲線と縦軸は概念的な表現であり、頻度・影響力などの実測値ではない。')
    s.save(out)


def fig34(out):
    s=SVG(34,'文化的表現を規定する多層構造','各水準の条件と相互作用を区別して分析する。',height=940)
    rows=[('社会・経済・制度','市場・権利・価値観・流通','purple'),('技術基盤','装置・計算機・通信・記録','blue'),('操作体系','選択・編集・合成・生成','muted'),('表現上の構成原理','時間・空間・反復・物語','amber'),('個別の文化的作品','映画・音楽・文学・ゲーム','teal')]
    for j,(title,sub,color) in enumerate(rows):
        y=157+j*132
        fill=f'{color}_bg' if f'{color}_bg' in C else 'bg'
        s.rect(160,y,720,105,fill=fill,stroke=color,r=12,sw=2)
        s.rect(160,y,12,105,fill=color,stroke='none',r=4)
        s.text(520,y+42,title,size=27,weight='bold',anchor='middle')
        s.text(520,y+79,sub,size=22,color='muted',anchor='middle')
        if j<4:
            s.line(499,y+106,499,y+130,color='blue',sw=2.5,arrow=True)
            s.line(541,y+130,541,y+106,color='teal',sw=2.5,arrow=True)
    s.text(62,372,'条件を',size=20,color='blue')
    s.text(62,404,'与える',size=20,color='blue')
    s.text(914,504,'変化を',size=20,color='teal')
    s.text(914,536,'返す',size=20,color='teal')
    s.text(520,845,'同じ技術でも、制度・美学・判断によって作品は異なる',size=22,anchor='middle',weight='bold')
    s.footer('理論的拡張｜矢印は相互の影響を表す。技術から作品への一方向の因果関係を仮定しない。')
    s.save(out)


def fig35(out):
    s=SVG(35,'創作者が設計する対象の拡張','作品・素材・規則・生成条件・変化規則を設計対象として区別する。',height=1000)
    rows=[('作品を設計する','特定の文章・画像・音楽','blue'),('作品の構成要素を設計する','モジュール・素材・部品','blue'),('作品の組合せ方を設計する','編集規則・アルゴリズム','amber'),('作品の生成条件を設計する','入力条件・制約・生成モデル','purple'),('作品が変化する規則を設計する','環境への適応・影響の取り込み方','teal')]
    for j,(title,sub,color) in enumerate(rows):
        x=45+j*30;y=157+j*145;w=950-j*60
        s.rect(x,y,w,117,fill=f'{color}_bg',stroke=color,r=12,sw=2)
        s.text(x+27,y+38,f'{j+1:02d}',size=20,color=color,weight='bold')
        s.text(x+86,y+42,title,size=24,weight='bold')
        s.text(x+86,y+82,sub,size=20,color='muted')
        ix=x+w-110;iy=y+27
        if j==0:
            for k,width in enumerate((75,61,72)):
                s.line(ix,iy+k*17,ix+width,iy+k*17,color=color,sw=3)
            s.path(f'M {ix} {iy+63} Q {ix+19} {iy+39} {ix+38} {iy+63} T {ix+76} {iy+63}',stroke=color,sw=2)
        elif j==1:
            for a in range(2):
                for b in range(3):s.rect(ix+b*26,iy+a*29,20,22,fill='paper',stroke=color,r=3)
        elif j==2:
            for k in range(3):
                s.circle(ix+9+k*28,iy+27,8,fill=color)
                if k<2:s.line(ix+17+k*28,iy+27,ix+28+k*28,iy+27,color=color,sw=2,arrow=True)
            s.path(f'M {ix+9} {iy+39} V {iy+63} H {ix+65} V {iy+39}',stroke=color,sw=2)
        elif j==3:
            sliders(s,ix,iy+9,77,46,color)
        else:
            s.path(f'M {ix+12} {iy+16} C {ix+48} {iy-5} {ix+84} {iy+9} {ix+74} {iy+35} C {ix+61} {iy+66} {ix+18} {iy+72} {ix+3} {iy+45}',stroke=color,sw=2.5,arrow=True)
            s.circle(ix+38,iy+32,8,fill=color)
        if j<4:s.line(520,y+118,520,y+143,color='line',sw=2,arrow=True)
    s.text(520,913,'作品を直接作る行為に、より多くの設計水準が加わる',size=22,anchor='middle',weight='bold',color='teal')
    s.footer('理論的拡張｜抽象度の追加を示すモデルであり、作家や技法の優劣を示す段階表ではない。')
    s.save(out)


def generate_all(out_dir):
    for fn in (fig25,fig26,fig27,fig28,fig29,fig30,fig31,fig32,fig33,fig34,fig35):
        fn(out_dir)


if __name__=='__main__':
    import sys
    generate_all(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'figures-text')
