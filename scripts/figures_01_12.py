"""Individually composed figures 01–12; designed for the article's original FIGs.

The drawings keep information and spatial relationships explicit.  No external
images, fonts, JavaScript or CSS are required by the generated SVG files.
"""
from pathlib import Path
from math import sin, cos, pi
from svgkit import SVG, C


def label(s, x, y, text, color='muted', size=18, anchor='middle'):
    s.text(x, y, text, size=size, color=color, anchor=anchor)


def landscape(s, x, y, w, h, *, person=False, sun=True, mesh=False):
    """A shared scene makes recording, compositing and CG directly comparable."""
    s.rect(x, y, w, h, fill='#deedf7', stroke='none', r=5)
    if sun:
        s.circle(x+w*.8, y+h*.24, min(w,h)*.1, fill='#efc768')
    s.path(f'M{x} {y+h} L{x+w*.34} {y+h*.22} L{x+w*.7} {y+h} Z',
           fill='#92b3ab', stroke='none')
    s.path(f'M{x+w*.4} {y+h} L{x+w*.7} {y+h*.48} L{x+w} {y+h} Z',
           fill='#5e8f84', stroke='none')
    if mesh:
        for k in range(1,5):
            yy=y+h*(.22+.78*k/5)
            xx=x+w*.34*(1-k/5)
            xx2=x+w*.34+w*.36*k/5
            s.line(xx, yy, xx2, yy, color='#476f76',sw=.8)
        for k in range(6):
            s.line(x+w*.34,y+h*.22,x+w*.7*k/5,y+h,color='#476f76',sw=.8)
    if person:
        human(s,x+w*.69,y+h*.46,h*.41,'amber')


def human(s, cx, top, h, color='amber'):
    s.circle(cx,top+h*.13,h*.13,fill=color)
    s.path(f'M{cx} {top+h*.3} V{top+h*.66} M{cx-h*.23} {top+h*.44} '
           f'L{cx} {top+h*.36} L{cx+h*.23} {top+h*.44} '
           f'M{cx} {top+h*.66} L{cx-h*.18} {top+h} '
           f'M{cx} {top+h*.66} L{cx+h*.18} {top+h}',
           stroke=color, sw=max(3,h*.075))


def checker(s,x,y,w,h,cell=16):
    s.rect(x,y,w,h,fill='paper',stroke='line',r=4)
    for a in range(int(w/cell)):
        for b in range(int(h/cell)):
            if (a+b)%2 == 0:
                s.rect(x+a*cell,y+b*cell,cell,cell,fill='#e8edf1',stroke='none',r=0)


def film_frame(s,x,y,w,h,kind='circle',letter=None):
    s.rect(x,y,w,h,fill='#eaf0f4',stroke='line',r=6)
    s.rect(x,y,w,16,fill='ink',stroke='none',r=0)
    s.rect(x,y+h-16,w,16,fill='ink',stroke='none',r=0)
    for k in range(max(2,int(w/32))):
        for yy in (y+4,y+h-12):
            s.rect(x+12+k*32,yy,14,8,fill='paper',stroke='none',r=2)
    cx=x+w*.5;cy=y+h*.5
    if kind=='circle':
        s.circle(cx,cy,min(w,h)*.24,fill='blue',opacity=.65)
    elif kind=='triangle':
        s.path(f'M{cx-w*.2} {cy+h*.23} L{cx} {cy-h*.25} L{cx+w*.2} {cy+h*.23} Z',fill='teal',stroke='none')
    elif kind=='square':
        s.rect(cx-w*.2,cy-h*.2,w*.4,h*.4,fill='amber',stroke='none',r=2)
    elif kind=='face':
        s.path(f'M{x+w*.18} {y+h*.84} Q{cx} {y+h*.49} {x+w*.82} {y+h*.84}',fill='#768b9b',stroke='none')
        s.ellipse(cx,cy-6,w*.17,h*.27,fill='#b8c4cd',stroke='ink',sw=1.4)
        s.circle(cx-w*.065,cy-h*.06,3,fill='ink')
        s.circle(cx+w*.065,cy-h*.06,3,fill='ink')
        s.path(f'M{cx} {cy-2} l-3 12 h7 M{cx-14} {cy+22} h28',stroke='ink',sw=1.5)
    elif kind=='soup':
        s.ellipse(cx,cy+22,w*.29,h*.14,fill='#a8b8c2',stroke='ink')
        s.path(f'M{cx-w*.27} {cy+20} Q{cx-w*.23} {cy+h*.35} {cx} {cy+h*.35} '
               f'Q{cx+w*.23} {cy+h*.35} {cx+w*.27} {cy+20}',fill='#becad2',stroke='ink')
        s.ellipse(cx,cy+19,w*.25,h*.09,fill='#657e8d',stroke='ink')
        for k in (-1,0,1):
            xx=cx+k*28
            s.path(f'M{xx} {cy-2} C{xx+15} {cy-20} {xx-12} {cy-29} {xx+4} {cy-45}',stroke='muted',sw=2)
    if letter:
        s.text(x+12,y+40,letter,size=20,color='ink',weight='bold')


def icon_camera(s,x,y,w=100):
    s.rect(x+9,y+w*.31,w*.74,w*.47,fill='blue_bg',stroke='blue',r=8)
    s.rect(x+w*.2,y+w*.19,w*.26,w*.15,fill='blue',stroke='none',r=3)
    s.circle(x+w*.47,y+w*.55,w*.19,fill='paper',stroke='blue',sw=3)
    s.circle(x+w*.47,y+w*.55,w*.11,fill='blue',opacity=.35)
    s.circle(x+w*.72,y+w*.42,w*.035,fill='blue')


def fig01(out):
    s=SVG(1,'メディア技術史と計算機技術史の合流',
          '記録・伝達と情報処理が接続され、文化的表現が計算の対象になる。',height=940)
    for x,title,col in [(65,'メディア技術史','blue'),(565,'計算機技術史','teal')]:
        s.rect(x,150,410,600,fill=col+'_bg',stroke='none',r=18)
        s.text(x+205,187,title,size=27,color=col,weight='bold',anchor='middle')
    left=[('写真','現実の記録'),('映画','時間の記録と編集'),('テレビ','映像の伝送')]
    right=[('計算機械','数値の処理'),('プログラム','処理手順の記述'),('コンピュータ','汎用的な情報処理')]
    for j in range(3):
        y=215+j*155
        for x,items,col in [(85,left,'blue'),(585,right,'teal')]:
            s.rect(x,y,370,120,fill='paper',stroke=col,r=12)
            s.text(x+133,y+46,items[j][0],size=27,weight='bold')
            s.text(x+133,y+85,items[j][1],size=20,color='muted')
            if j<2: s.line(x+185,y+126,x+185,y+147,color=col,arrow=True,sw=2.5)
        xx=100
        if j==0: icon_camera(s,xx,230,95)
        elif j==1: film_frame(s,xx,386,105,76,'circle')
        else:
            s.rect(xx+2,y+20,105,72,fill='blue_bg',stroke='blue',r=8)
            landscape(s,xx+10,y+28,89,55)
            s.line(xx+55,y+13,xx+30,y+2,color='blue');s.line(xx+55,y+13,xx+80,y+2,color='blue')
        xx=600
        if j==0:
            s.rect(xx+8,y+20,90,80,fill='teal_bg',stroke='teal',r=6)
            for rr in range(3):
                for cc in range(3): s.circle(xx+30+cc*23,y+42+rr*20,5,fill='teal')
        elif j==1:
            s.rect(xx+8,y+16,90,88,fill='teal_bg',stroke='teal',r=6)
            for k,L in enumerate([52,67,40,58]): s.line(xx+20,y+35+k*16,xx+20+L,y+35+k*16,color='teal',sw=4)
        else:
            s.rect(xx+3,y+22,104,64,fill='teal_bg',stroke='teal',r=5)
            s.line(xx+55,y+87,xx+55,y+100,color='teal',sw=4)
            s.line(xx+27,y+101,xx+83,y+101,color='teal',sw=4)
            label(s,xx+55,y+62,'01',color='teal',size=27)
    s.polyline([(270,645),(270,713),(520,766)],color='blue',sw=3,arrow=True)
    s.polyline([(770,645),(770,713),(520,766)],color='teal',sw=3,arrow=True)
    s.rect(220,765,600,88,fill='ink',stroke='none',r=14)
    s.text(520,803,'ニューメディア',size=27,color='paper',anchor='middle',weight='bold')
    s.text(520,833,'画像・文章・音楽・映像がプログラムで操作可能になる',size=20,color='paper',anchor='middle')
    s.footer('原著の図式化｜二つの歴史の合流を示し、発明年代の厳密な順序を示すものではない。')
    s.save(out)


def fig02(out):
    s=SVG(2,'ニューメディアの五原理と依存関係',
          '数値表現とモジュール性が、自動化と可変性を支える。',height=900)
    s.rect(60,150,920,190,fill='blue_bg',stroke='blue',r=16,dash='6 5')
    s.text(520,184,'技術的な成立条件',size=22,color='blue',weight='bold',anchor='middle')
    s.box(90,207,400,105,'01　数値表現','計算できるデータとして記述',accent='blue',title_size=27)
    s.box(550,207,400,105,'02　モジュール性','部品の独立性を維持',accent='blue',title_size=27)
    s.line(290,340,290,385,color='blue',sw=2.5)
    s.line(750,340,750,385,color='blue',sw=2.5)
    s.line(290,385,750,385,color='blue',sw=2.5)
    s.line(290,385,290,425,color='blue',sw=2.5,arrow=True)
    s.line(750,385,750,425,color='blue',sw=2.5,arrow=True)
    s.box(90,425,400,110,'03　自動化','制作・処理・検索を実行',accent='teal',title_size=27)
    s.box(550,425,400,110,'04　可変性','条件ごとに異なる版を構成',accent='teal',title_size=27)
    s.polyline([(290,535),(290,572),(750,572),(750,535)],color='teal',sw=2.5)
    s.line(520,572,520,615,color='teal',sw=2.5,arrow=True)
    s.rect(60,615,920,220,fill='purple_bg',stroke='purple',r=16)
    s.text(520,654,'05　文化的トランスコーディング',size=27,color='purple',weight='bold',anchor='middle')
    s.box(95,683,335,120,'計算機の論理','データ構造・変数・操作',accent='purple',title_size=24)
    s.box(610,683,335,120,'文化の論理','物語・意味・構図',accent='amber',title_size=24)
    s.line(447,726,594,726,color='purple',sw=3,arrow=True)
    s.line(594,767,447,767,color='amber',sw=3,arrow=True)
    label(s,520,697,'相互に影響',size=18,color='muted')
    s.footer('原著の図式化｜五原理は一列の発展段階ではなく、依存と相互作用を持つ。')
    s.save(out)


def fig03(out):
    s=SVG(3,'文化的インターフェースの成立',
          '印刷物・映画・HCIの慣習が、同一の画面に重なる。',height=1010)
    cols=[(50,'印刷文化','ページ・順序・参照','amber'),(370,'映画文化','フレーム・視点・時間','blue'),(690,'HCI','メニュー・操作・制御','teal')]
    for x,title,sub,col in cols:
        s.rect(x,155,300,280,fill=col+'_bg',stroke=col,r=14)
        s.text(x+150,192,title,size=24,color=col,anchor='middle',weight='bold')
        label(s,x+150,412,sub,size=18)
    # An opened book, with a visible page gutter and index.
    s.path('M77 244 Q134 220 199 242 Q266 220 323 244 V367 Q259 343 199 365 Q134 343 77 367 Z',fill='paper',stroke='amber',sw=2)
    s.line(199,242,199,365,color='amber',sw=2)
    for yy in [262,281,300,319,338]:
        s.line(94,yy,180,yy-5,color='amber',sw=2)
        s.line(217,yy-5,304,yy,color='amber',sw=2)
    # Film image and camera reels.
    film_frame(s,397,244,246,119,'circle')
    s.circle(435,230,20,fill='paper',stroke='blue',sw=2)
    s.circle(480,230,20,fill='paper',stroke='blue',sw=2)
    for cx in [435,480]:
        for k in range(4): s.circle(cx+10*cos(k*pi/2),230+10*sin(k*pi/2),4,fill='blue')
    # A miniature desktop with overlapping windows and pointer.
    s.rect(718,232,244,143,fill='paper',stroke='teal',r=8)
    s.rect(718,232,244,22,fill='teal',stroke='none',r=4)
    for x in [730,745,760]:s.circle(x,243,3,fill='paper')
    s.rect(736,269,120,82,fill='teal_bg',stroke='teal',r=4)
    s.rect(801,291,144,67,fill='paper',stroke='teal',r=4)
    for yy in [309,325,341]:s.line(815,yy,925,yy,color='teal',sw=2)
    s.path('M922 340 L922 371 L932 362 L941 377 L948 373 L938 357 L952 356 Z',fill='ink',stroke='paper',sw=1.3)
    for xx in [200,520,840]:s.line(xx,435,xx,476,color='line',sw=2)
    s.line(200,476,840,476,color='line',sw=2)
    s.line(520,476,520,500,color='line',sw=2,arrow=True)
    s.box(260,500,520,68,'文化的インターフェース',accent='teal',title_size=27)
    # The lower browser combines all three traditions visibly.
    s.rect(90,605,860,292,fill='paper',stroke='ink',r=12,sw=2)
    s.rect(90,605,860,36,fill='ink',stroke='none',r=7)
    for xx in [111,129,147]:s.circle(xx,623,4,fill='paper',opacity=.7)
    s.rect(195,614,670,17,fill='#486276',stroke='none',r=5)
    s.rect(108,659,170,219,fill='amber_bg',stroke='none',r=5)
    label(s,193,690,'ページ',size=20,color='amber')
    for yy,L in [(716,116),(742,100),(768,116),(794,88),(820,106),(846,88)]:
        s.line(129,yy,129+L,yy,color='amber',sw=4)
    landscape(s,300,659,450,153)
    s.circle(525,735,25,fill='ink',opacity=.7)
    s.path('M517 720 L540 735 L517 750 Z',fill='paper',stroke='none')
    s.rect(770,659,160,219,fill='teal_bg',stroke='none',r=5)
    label(s,850,690,'操作パネル',size=20,color='teal')
    for k,t in enumerate(['再生','検索','共有']):
        s.box(785,708+k*52,130,40,t,accent='teal',title_size=18)
    for yy,L in [(835,330),(854,400),(873,285)]:s.line(300,yy,300+L,yy,color='muted',sw=3)
    label(s,520,936,'ページ構造と映像フレームと操作体系を一つの画面で経験する。',size=22,color='ink')
    s.footer('原著の図式化｜資料写真の代わりに、各伝統の機能を示すベクター図版を配置した。')
    s.save(out)


def fig04(out):
    s=SVG(4,'操作体系と表現可能性',
          '素材と操作の選択が、同じ制作環境から異なる作品を生む。',height=860)
    label(s,520,175,'素材の集合',color='ink',size=24)
    for j,(t,c) in enumerate([('画像','blue'),('音声','teal'),('文章','amber'),('映像','purple')]):
        x=55+j*245
        s.rect(x,199,220,128,fill=c+'_bg',stroke=c,r=10)
        if j==0:landscape(s,x+38,214,144,70)
        elif j==1:
            for k in range(35):
                amp=7+22*abs(sin(k*1.7)*sin(k*.21))
                s.line(x+25+k*5,250-amp,x+25+k*5,250+amp,color=c,sw=3)
        elif j==2:
            for k,L in enumerate([137,155,121,144]):s.line(x+33,225+k*16,x+33+L,225+k*16,color=c,sw=4)
        else:film_frame(s,x+38,214,144,70,'triangle')
        label(s,x+110,311,t,size=22,color=c)
        s.line(x+110,327,x+110,350,color='line',sw=2)
    s.line(165,350,900,350,color='line',sw=2)
    s.line(520,350,520,385,color='line',sw=2,arrow=True)
    s.rect(120,385,800,221,fill='blue_bg',stroke='blue',r=14)
    s.text(520,424,'ソフトウェアが提供する操作体系',size=27,color='blue',weight='bold',anchor='middle')
    for j,t in enumerate(['選択','変換','合成','複製','検索','遠隔操作']):
        x=150+(j%3)*250;y=450+(j//3)*71
        s.box(x,y,220,55,t,accent='blue',title_size=22)
    s.line(520,606,520,636,color='line',sw=2)
    s.line(220,636,820,636,color='line',sw=2)
    for j in range(3):
        x=90+j*300
        s.line(x+130,636,x+130,665,color='line',sw=2,arrow=True)
        s.rect(x,665,260,127,fill='teal_bg',stroke='teal',r=10)
        if j==0:
            landscape(s,x+20,683,220,66,person=True)
        elif j==1:
            for k in range(25):
                a=5+18*abs(sin(k*1.9))
                s.line(x+32+k*8,714-a,x+32+k*8,714+a,color='teal',sw=3)
        else:
            s.circle(x+65,714,26,fill='purple',opacity=.65)
            for k,L in enumerate([106,130,85]):s.line(x+110,692+k*19,x+110+L,692+k*19,color='muted',sw=3)
        label(s,x+130,776,f'作品 {chr(65+j)}',size=20,color='teal')
    s.footer('原著の図式化｜作品ごとの違いを、素材と操作の組合せとして捉える。')
    s.save(out)


def fig05(out):
    s=SVG(5,'モンタージュとコンポジティング',
          '時間の配列と、同一空間への統合では、素材間の関係の見せ方が異なる。',height=1100)
    s.text(55,174,'モンタージュ',size=27,color='blue',weight='bold')
    s.text(55,207,'ショットを並べ、前後関係によって意味を構成する。',size=22)
    for j,k in enumerate(['face','soup','face']):
        x=65+j*335
        film_frame(s,x,240,245,155,k)
        label(s,x+122.5,426,['顔','スープ','同じ顔'][j],size=20)
        if j<2:s.line(x+258,318,x+320,318,color='blue',sw=3,arrow=True)
    s.line(65,455,975,455,color='blue',sw=2,arrow=True)
    label(s,520,483,'時間的な配列 → 観客が関係を読み取る',size=22,color='blue')
    s.line(55,519,985,519,color='line',sw=1)
    s.text(55,562,'コンポジティング',size=27,color='teal',weight='bold')
    s.text(55,595,'独立した素材を、一つの連続した視覚空間へ統合する。',size=22)
    for j in range(3):
        x=85+j*335
        if j==0:landscape(s,x,630,200,120,sun=False)
        else:
            checker(s,x,630,200,120,20)
            if j==1:human(s,x+100,644,96,'amber')
            else:
                for rr,alpha in [(51,.08),(39,.15),(27,.28),(16,.8)]:s.circle(x+100,690,rr,fill='#e8b74e',opacity=alpha)
        label(s,x+100,780,['背景レイヤー','人物レイヤー','光源レイヤー'][j],size=20)
        s.polyline([(x+100,792),(x+100,818),(520,840)],color='teal',sw=2,arrow=True)
    landscape(s,340,844,360,156,person=True,sun=True)
    s.rect(340,844,360,156,fill='none',stroke='teal',r=5,sw=2)
    label(s,520,1034,'合成結果：素材の境界を消去することも、強調することもできる。',size=20,color='ink')
    s.footer('原著の図式化｜顔とスープは配列の説明用図版であり、特定の映画フレームの転載ではない。')
    s.save(out)


def fig06(out):
    s=SVG(6,'リアリズムは何を模倣するのか',
          'CGは現実の物理特性と、写真・映画が形成した視覚的慣習を再現する。',height=940)
    positions=[170,335,500,690]
    labels=[('物理的な現実','光・形・空間'),('写真・映画','光学装置を介した表象'),('現実らしさの視覚的慣習','遠近法・被写界深度・粒子・ブラー'),('CGによる写実的映像','物理計算と、メディアの慣習の再現')]
    colors=['blue','blue','amber','teal']
    for j,(y,(title,sub),col) in enumerate(zip(positions,labels,colors)):
        s.rect(280,y,680,120,fill=col+'_bg',stroke=col,r=12)
        if j==0:landscape(s,299,y+18,160,84,sun=True)
        elif j==1:
            landscape(s,305,y+23,148,74,sun=True)
            s.rect(299,y+17,160,86,fill='none',stroke='ink',r=3,sw=6)
            s.circle(438,y+83,10,fill='paper',stroke='ink',sw=1.5)
        elif j==2:
            s.circle(348,y+60,37,fill='paper',stroke='amber',sw=2)
            for k in range(6):
                a=k*pi/3
                s.line(348+34*cos(a),y+60+34*sin(a),348+12*cos(a+.8),y+60+12*sin(a+.8),color='amber',sw=3)
            for rr,a in [(18,.08),(12,.15),(6,.7)]:s.circle(423,y+59,rr,fill='amber',opacity=a)
        else:landscape(s,299,y+18,160,84,mesh=True)
        s.text(487,y+46,title,size=24,color=col,weight='bold')
        s.text(487,y+86,sub,size=18,color='muted')
        if j<3:s.line(620,y+120,620,positions[j+1]-10,color=col,sw=2.5,arrow=True)
    s.polyline([(280,230),(205,230),(205,750),(280,750)],color='blue',sw=2.5,dash='7 6',arrow=True)
    s.text(60,424,'物理特性を\n直接計算',size=20,color='blue')
    s.text(60,545,'既存メディアの\n慣習も継承',size=20,color='amber')
    s.line(187,528,267,555,color='amber',sw=2,arrow=True)
    label(s,520,862,'「現実らしい」という判断は、歴史的に形成された見方にも依存する。',size=22,color='ink')
    s.footer('原著の図式化｜写実性を、現実との一致だけに還元しないための整理である。')
    s.save(out)


def fig07(out):
    s=SVG(7,'データベースと物語',
          '同じ素材集合から、選択と配列によって異なる系列を構成する。',height=1120)
    words=['出生','出会い','別離','回想','手紙','再会','事故','旅']
    s.rect(60,160,920,178,fill='bg',stroke='line',r=14)
    s.text(520,191,'データベース：選択可能な要素の集合',size=24,weight='bold',anchor='middle')
    for j,t in enumerate(words):
        x=91+(j%4)*225;y=211+(j//4)*61
        s.box(x,y,183,45,t,accent='blue',title_size=20)
    s.line(520,338,520,366,color='line',sw=2,arrow=True)
    label(s,520,395,'選択し、意味のある順序に配列する',size=20,color='muted')
    stories=[('物語 A',['出生','出会い','別離','再会'],'teal'),('物語 B',['別離','回想','出会い','再会'],'amber'),('物語 C',['事故','手紙','旅','再会'],'purple')]
    for r,(name,seq,col) in enumerate(stories):
        y=424+r*81
        s.text(70,y+34,name,size=22,color=col,weight='bold')
        for j,t in enumerate(seq):
            x=240+j*185
            s.box(x,y,150,57,t,accent=col,title_size=22)
            if j<3:s.line(x+156,y+28.5,x+179,y+28.5,color=col,sw=2,arrow=True)
    s.line(60,688,980,688,color='line',sw=1)
    s.text(60,730,'パラディグムとシンタグム',size=27,weight='bold')
    s.text(60,764,'縦：選択可能な候補　／　横：実際に構成された連鎖',size=22,color='muted')
    paradigm=[['私','昨日','本','読んだ'],['彼','今日','映画','観た'],['彼女','明日','音楽','聴く']]
    s.rect(170,858,780,55,fill='teal_bg',stroke='teal',r=8,sw=2)
    for r,row in enumerate(paradigm):
        for j,t in enumerate(row):
            x=190+j*190;y=801+r*64
            s.rect(x,y,150,48,fill='paper' if r!=1 else 'teal_bg',stroke='line' if r!=1 else 'teal',r=5)
            s.text(x+75,y+32,t,size=22,anchor='middle',color='teal' if r==1 else 'ink',weight='bold' if r==1 else 'regular')
    s.line(130,806,130,977,color='blue',sw=2.5,arrow=True,start_arrow=True)
    s.text(78,840,'候補',size=20,color='blue')
    s.text(78,867,'の軸',size=20,color='blue')
    s.line(181,997,942,997,color='teal',sw=2.5,arrow=True)
    s.text(560,1040,'彼は今日、映画を観た。',size=24,color='teal',weight='bold',anchor='middle')
    s.footer('原著の図式化｜素材の集合が存在するだけで、物語が成立するわけではない。')
    s.save(out)


def room(s,x,y,w,h,name,doors=()):
    """Room with real gaps in its walls, not a generic flowchart node."""
    s.rect(x,y,w,h,fill='paper',stroke='none',r=0)
    gap=48
    for side in ['top','bottom','left','right']:
        if side in ['top','bottom']:
            yy=y if side=='top' else y+h
            if side in doors:
                s.line(x,yy,x+w/2-gap/2,yy,color='ink',sw=5)
                s.line(x+w/2+gap/2,yy,x+w,yy,color='ink',sw=5)
            else:s.line(x,yy,x+w,yy,color='ink',sw=5)
        else:
            xx=x if side=='left' else x+w
            if side in doors:
                s.line(xx,y,xx,y+h/2-gap/2,color='ink',sw=5)
                s.line(xx,y+h/2+gap/2,xx,y+h,color='ink',sw=5)
            else:s.line(xx,y,xx,y+h,color='ink',sw=5)
    s.text(x+15,y+31,name,size=20,weight='bold')


def fig08(out):
    s=SVG(8,'ナビゲーション可能な空間',
          '移動・発見・選択が、利用者の経験の順序を構成する。',height=1060)
    s.text(60,174,'物語：時間的な進行',size=24,color='blue',weight='bold')
    for j,t in enumerate(['導入','展開','転換','結末']):
        x=60+j*245
        s.box(x,201,190,62,t,accent='blue',title_size=24)
        if j<3:s.line(x+198,232,x+235,232,color='blue',sw=2.5,arrow=True)
    s.line(60,306,980,306,color='line',sw=1)
    s.text(60,351,'空間探索：経路が経験を構成する',size=24,color='teal',weight='bold')
    s.rect(60,383,920,568,fill='bg',stroke='line',r=15)
    coords=[(100,420),(400,420),(700,420),(100,638),(400,638),(700,638)]
    doors=[('bottom',),('right','bottom'),('left','bottom'),('top','right'),('top','left','right','bottom'),('top','left')]
    for k,((x,y),dd) in enumerate(zip(coords,doors)):
        room(s,x,y,240,164,f'空間 {chr(65+k)}',dd)
    # Paths cross room openings and corridors, rather than walls.
    path=[(220,518),(220,720),(520,720),(520,502),(820,502),(820,720),(520,720),(520,891)]
    s.polyline(path,color='teal',sw=4,dash='10 7',arrow=True)
    s.circle(220,518,9,fill='teal',stroke='paper',sw=3)
    label(s,220,486,'START',color='teal',size=18)
    for xx,yy in [(283,463),(593,463),(877,762)]:
        s.circle(xx,yy,11,fill='amber',stroke='paper',sw=3)
        s.path(f'M{xx-4} {yy} h8 M{xx} {yy-4} v8',stroke='paper',sw=2)
    s.box(410,863,220,59,'出口',accent='teal',title_size=24)
    s.circle(120,982,7,fill='amber')
    s.text(140,990,'発見可能な情報',size=20,color='muted')
    s.line(390,981,450,981,color='teal',sw=4,dash='10 7')
    s.text(468,990,'利用者の移動経路の一例',size=20,color='muted')
    s.footer('原著の図式化｜空間・配置・移動規則が経験を条件づける。実在ゲームのマップではない。')
    s.save(out)


def fig09(out):
    s=SVG(9,'デジタル映画と映画史の非線形性',
          '描画や反復の技法は消えず、新しい技術的条件のもとで再浮上する。',height=1100)
    rows=[(167,'映画以前','描画・反復・循環運動','19世紀'),(365,'映画の成立','写真技術による現実の記録','19世紀末'),(563,'映画の制度化','撮影と編集を中心とする制作','20世紀'),(761,'デジタル映画','撮影・描画・合成・アニメーション','デジタル化')]
    s.line(127,204,127,916,color='line',sw=3,arrow=True)
    for j,(y,title,desc,era) in enumerate(rows):
        s.circle(127,y+43,12,fill='teal' if j==3 else 'blue',stroke='paper',sw=4)
        s.text(40,y+88,era,size=18,color='muted')
        s.rect(169,y,699,158,fill='teal_bg' if j==3 else 'bg',stroke='teal' if j==3 else 'line',r=12)
        s.text(415,y+48,title,size=27,weight='bold',color='teal' if j==3 else 'ink')
        s.text(415,y+88,desc,size=20,color='muted')
        xx=203
        if j==0:
            s.ellipse(xx+75,y+53,72,24,fill='amber_bg',stroke='amber',sw=2)
            s.path(f'M{xx+3} {y+53} V{y+105} Q{xx+75} {y+146} {xx+147} {y+105} V{y+53}',fill='amber_bg',stroke='amber',sw=2)
            for k in range(6):s.rect(xx+15+k*24,y+70,9,31,fill='amber',stroke='none',r=2)
            s.path(f'M{xx+30} {y+31} Q{xx+80} {y+4} {xx+120} {y+29}',stroke='amber',sw=2,arrow=True)
        elif j==1:
            film_frame(s,xx,y+35,150,90,'face')
        elif j==2:
            s.rect(xx,y+91,170,26,fill='blue_bg',stroke='blue',r=4)
            for cx in [xx+40,xx+128]:
                s.circle(cx,y+65,32,fill='paper',stroke='blue',sw=2)
                for k in range(5):s.circle(cx+17*cos(k*2*pi/5),y+65+17*sin(k*2*pi/5),5,fill='blue')
            s.line(xx+40,y+99,xx+128,y+99,color='blue',sw=4)
        else:
            s.rect(xx,y+25,170,107,fill='paper',stroke='teal',r=6)
            landscape(s,xx+8,y+34,107,64,person=True)
            for k in range(3):s.rect(xx+124,y+34+k*25,35,17,fill=['blue_bg','amber_bg','purple_bg'][k],stroke='teal',r=2)
            for k in range(3):s.rect(xx+8,y+105+k*7,145,4,fill='teal',stroke='none',r=1,opacity=.35)
    s.path('M881 842 H963 V214 H884',stroke='teal',sw=3,dash='9 6',arrow=True)
    s.rect(889,427,105,239,fill='paper',stroke='none',r=8)
    s.text(941,465,'手描き\n反復\n合成\n\n再浮上',size=22,color='teal',weight='bold',anchor='middle',line_height=36)
    label(s,520,997,'「記録技術の一方向の進歩」だけでは映画史を説明できない。',size=24,color='ink')
    s.footer('原著の図式化｜過去の表現技法が、新しい制作環境に取り込まれる関係を示す。')
    s.save(out)


def fig10(out):
    s=SVG(10,'時間的モンタージュと空間的モンタージュ',
          '前後関係に、配置・大きさ・同時性という構成変数が加わる。',height=950)
    s.text(60,174,'時間的モンタージュ',size=27,color='blue',weight='bold')
    for j,(kind,l) in enumerate([('circle','A'),('triangle','B'),('square','C')]):
        x=60+j*330
        film_frame(s,x,208,260,169,kind,l)
        if j<2:s.line(x+272,292,x+319,292,color='blue',sw=3,arrow=True)
        label(s,x+130,410,f'ショット {l}',size=22,color='blue')
    s.line(60,438,980,438,color='blue',sw=2,arrow=True)
    label(s,520,470,'画面は時間に沿って A → B → C に切り替わる',size=22)
    s.line(60,508,980,508,color='line',sw=1)
    s.text(60,553,'空間的モンタージュ',size=27,color='teal',weight='bold')
    s.rect(60,584,920,277,fill='ink',stroke='ink',r=8)
    s.rect(72,596,502,253,fill='blue_bg',stroke='none',r=3)
    s.circle(323,704,70,fill='blue',opacity=.65)
    label(s,323,827,'ショット A',size=24,color='blue')
    s.rect(586,596,382,120,fill='teal_bg',stroke='none',r=3)
    s.path('M740 691 L777 617 L814 691 Z',fill='teal',stroke='none')
    label(s,930,698,'B',size=22,color='teal')
    s.rect(586,728,382,121,fill='amber_bg',stroke='none',r=3)
    s.rect(726,749,102,66,fill='amber',stroke='none',r=2)
    label(s,930,831,'C',size=22,color='amber')
    s.footer('原著の図式化｜複数の画面は、異なる時間軸で進みながら同一空間に共存できる。')
    s.save(out)


def fig11(out):
    s=SVG(11,'表現を操作する抽象度の拡張',
          '後から加わった操作は以前の操作を置き換えず、共存する。',height=860)
    s.line(45,740,45,166,color='muted',sw=2,arrow=True)
    s.text(65,170,'操作の抽象度',size=20,color='muted')
    items=[(80,616,'物質の操作','顔料・筆致','絵画・彫刻','blue'),(245,506,'信号の操作','光・音響信号','写真・録音','blue'),(410,396,'データの操作','コピー・変換・合成','デジタルメディア','teal'),(575,286,'規則の操作','状態・イベント','インタラクティブ作品','teal'),(740,176,'生成条件の操作','参照・制約・入力','生成AI','purple')]
    for x,y,t,sub,medium,col in items:
        s.rect(x,y,245,94,fill=col+'_bg',stroke=col,r=11)
        s.text(x+122.5,y+31,t,size=22,color=col,weight='bold',anchor='middle')
        s.text(x+122.5,y+59,sub,size=18,color='muted',anchor='middle')
        s.text(x+122.5,y+83,medium,size=18,anchor='middle')
    s.path('M80 730 H325 V620 H490 V510 H655 V400 H820 V290 H985',stroke='line',sw=2.2,dash='6 5')
    s.text(520,784,'一つの制作行為で、複数の水準の操作を組み合わせられる。',size=22,anchor='middle')
    s.footer('理論的拡張｜厳密な年代順、技術の優劣、不可逆な発展段階を示す図ではない。')
    s.save(out)


def fig12(out):
    s=SVG(12,'音楽制作における五原理',
          '数値化された音響をトラックで分離し、処理・変奏・再構成する。',height=1100)
    s.rect(55,155,930,715,fill='#f7f9fb',stroke='ink',r=12,sw=2)
    s.rect(55,155,930,55,fill='ink',stroke='none',r=8)
    s.text(78,191,'DAW ／ 音楽制作環境',size=24,color='paper',weight='bold')
    s.circle(685,182,9,fill='red')
    s.rect(715,174,17,17,fill='paper',stroke='none',r=1)
    s.path('M756 170 L775 182 L756 194 Z',fill='paper',stroke='none')
    s.text(819,190,'120 BPM',size=20,color='paper')
    # Ruler and a repeated time grid.
    s.rect(230,210,733,40,fill='blue_bg',stroke='none',r=0)
    for k in range(9):
        xx=242+k*87
        label(s,xx,237,str(k+1),size=18)
        s.line(xx,250,xx,843,color='#d5dfe7',sw=1)
    tracks=[('PIANO','blue'),('BASS','teal'),('DRUMS','amber'),('VOCAL','purple')]
    for r,(name,col) in enumerate(tracks):
        y=266+r*143
        s.rect(70,y,145,125,fill=col+'_bg',stroke=col,r=6)
        s.text(142.5,y+35,name,size=20,color=col,weight='bold',anchor='middle')
        for xx,t in [(88,'M'),(132,'S')]:
            s.rect(xx,y+52,32,28,fill='paper',stroke=col,r=4)
            s.text(xx+16,y+73,t,size=18,color=col,anchor='middle')
        s.line(88,y+100,190,y+100,color=col,sw=4)
        s.circle(151-r*8,y+100,6,fill=col)
        # Two independently editable clips, with a clearly visible gap.
        clips=[(242,293),(552,402)] if r!=2 else [(242,171),(430,171),(618,171),(806,148)]
        for a,(xx,ww) in enumerate(clips):
            s.rect(xx,y+8,ww,105,fill=col+'_bg',stroke=col,r=5)
            s.rect(xx,y+8,ww,21,fill=col,stroke='none',r=3,opacity=.85)
            s.text(xx+9,y+25,f'{name.lower()}_{a+1:02d}',size=18,color='paper')
            mid=y+67
            count=max(20,int(ww/4))
            for k in range(count):
                xk=xx+7+(ww-14)*k/(count-1)
                if r==2:
                    phase=k%18
                    amp=30*(.74**phase)+2
                else:
                    amp=3+28*abs(sin(k*.53+r)*sin(k*.14+r*.7))*max(.2,abs(sin(k*.034+1)))
                s.line(xk,mid-amp,xk,mid+amp,color=col,sw=1.5)
            # MIDI/event marks make the piano clip visibly structured.
            if r==0:
                for k in range(5):s.rect(xx+12+k*(ww-25)/5,y+95-k%2*7,24,5,fill=col,stroke='none',r=1)
        if r==3:
            s.polyline([(242,y+104),(390,y+104),(463,y+88),(600,y+88),(720,y+107),(845,y+79),(954,y+79)],color='red',sw=2.5)
            for xx,yy in [(390,y+104),(463,y+88),(720,y+107),(845,y+79)]:s.circle(xx,yy,4,fill='paper',stroke='red',sw=2)
    # Shared playhead traverses all independent tracks.
    s.path('M650 237 H670 L660 250 Z',fill='red',stroke='none')
    s.line(660,250,660,845,color='red',sw=2)
    s.line(520,870,520,906,color='line',sw=2,arrow=True)
    for j,(t,c) in enumerate([('ミックス A','blue'),('編曲 B','teal'),('バージョン C','purple')]):
        x=80+j*315
        s.box(x,922,280,60,t,accent=c,title_size=22)
    s.text(520,1028,'トラックの分離・自動処理・複数版が、作曲と編集の思考に入り込む。',size=22,anchor='middle')
    s.footer('理論的拡張｜波形・音符・オートメーションは説明用の模式表現である。')
    s.save(out)


def generate_all(out_dir):
    out_dir=Path(out_dir)
    out_dir.mkdir(parents=True,exist_ok=True)
    for f in [fig01,fig02,fig03,fig04,fig05,fig06,fig07,fig08,fig09,fig10,fig11,fig12]:
        f(out_dir)


if __name__=='__main__':
    generate_all(Path(__file__).resolve().parents[1]/'figures')
