"""FIG 13–24: individually composed, editable SVG illustrations."""
from pathlib import Path
import math
from svgkit import SVG, C


def label(s, x, y, txt, size=22, color='ink', weight='regular', anchor='start'):
    s.text(x,y,txt,size=size,color=color,weight=weight,anchor=anchor)


def panel(s,x,y,w,h,title,accent='blue',number=None):
    s.rect(x,y,w,h,fill='paper',stroke='line',r=16)
    s.rect(x,y,w,47,fill=accent+'_bg',stroke='none',r=16)
    s.rect(x,y+23,w,24,fill=accent+'_bg',stroke='none',r=0)
    label(s,x+20,y+32,title,22,accent,'bold')


def art(s,x,y,w,h,kind='landscape',accent='blue'):
    """Small illustrative artworks, never an external raster."""
    s.rect(x,y,w,h,fill='blue_bg',stroke='line',r=4)
    if kind=='landscape':
        s.circle(x+w*.78,y+h*.24,min(w,h)*.12,fill='amber',opacity=.65)
        s.path(f'M{x} {y+h} L{x+w*.34} {y+h*.32} L{x+w*.68} {y+h} Z',stroke='none',fill='teal',opacity=.65)
        s.path(f'M{x+w*.44} {y+h} L{x+w*.76} {y+h*.5} L{x+w} {y+h} Z',stroke='none',fill='blue',opacity=.5)
    elif kind=='circle':
        s.circle(x+w/2,y+h/2,min(w,h)*.28,fill=accent,opacity=.75)
    elif kind=='triangle':
        s.path(f'M{x+w*.2} {y+h*.78} L{x+w*.5} {y+h*.2} L{x+w*.8} {y+h*.78} Z',stroke='none',fill=accent,opacity=.75)
    elif kind=='bars':
        for k in range(4):
            hh=h*(.28+.14*k)
            s.rect(x+w*(.15+.19*k),y+h*.85-hh,w*.12,hh,fill=accent,stroke='none',r=1,opacity=.4+.15*k)
    elif kind=='square':
        s.rect(x+w*.25,y+h*.23,w*.5,h*.54,fill=accent,stroke='none',r=2,opacity=.75)
    elif kind=='rings':
        s.circle(x+w/2,y+h/2,min(w,h)*.29,fill='none',stroke=accent,sw=5)
        s.circle(x+w/2,y+h/2,min(w,h)*.13,fill=accent)


def book(s,x,y,w,h):
    s.path(f'M{x+w/2} {y+h*.12} Q{x+w*.23} {y} {x} {y+h*.1} V{y+h*.92} Q{x+w*.25} {y+h*.8} {x+w/2} {y+h} Q{x+w*.75} {y+h*.8} {x+w} {y+h*.92} V{y+h*.1} Q{x+w*.77} {y} {x+w/2} {y+h*.12} Z',fill='amber_bg',stroke='amber',sw=2)
    s.line(x+w/2,y+h*.12,x+w/2,y+h*.95,color='amber')
    for k in range(5):
        yy=y+h*(.25+.115*k)
        s.line(x+w*.1,yy,x+w*.42,yy+3,color='amber',sw=2)
        s.line(x+w*.58,yy+3,x+w*.9,yy,color='amber',sw=2)


def document(s,x,y,w,h,accent='blue'):
    s.rect(x,y,w,h,fill='paper',stroke=accent,r=3)
    for k in range(4):
        s.line(x+w*.16,y+h*(.25+.15*k),x+w*(.82 if k!=3 else .63),y+h*(.25+.15*k),color=accent,sw=2)


def figure13():
    s=SVG(13,'物語・データベース・生成モデル','保持されるものと、表現を構成する操作を比較する。',height=1010)
    panel(s,40,148,960,185,'01  物語｜構成された系列','blue')
    for k,t in enumerate('ABCD'):
        xx=145+k*205
        s.rect(xx,219,126,63,fill='blue_bg',stroke='blue',r=10)
        label(s,xx+63,261,t,27,'blue','bold','middle')
        if k<3:s.line(xx+126,250,xx+192,250,color='blue',sw=2.5,arrow=True)
    label(s,520,314,'配列が作品の展開を規定する',18,'muted',anchor='middle')

    panel(s,40,351,960,280,'02  データベース｜明示的に保存された要素の集合','teal')
    selected={0,2,5}
    for k,t in enumerate('ABCDEFGH'):
        xx=90+(k%4)*135; yy=424+(k//4)*70
        s.rect(xx,yy,105,49,fill='teal_bg' if k in selected else 'bg',stroke='teal' if k in selected else 'line',r=8,sw=2 if k in selected else 1.5)
        label(s,xx+52.5,yy+33,t,24,'teal' if k in selected else 'muted','bold','middle')
    s.path('M650 454 H697 V517 H728',stroke='teal',sw=2.5,arrow=True)
    label(s,690,427,'選択',18,'teal',anchor='middle')
    s.rect(740,461,210,110,fill='teal_bg',stroke='teal',r=12)
    label(s,845,502,'C → F → A',27,'teal','bold','middle')
    label(s,845,536,'選択された系列',18,'muted',anchor='middle')
    label(s,520,608,'集合と系列を分離し、異なる経路を構成できる',18,'muted',anchor='middle')

    panel(s,40,649,960,291,'03  生成モデル｜学習によって獲得された関係','purple')
    s.rect(81,721,490,154,fill='purple_bg',stroke='line',r=10)
    pts=[(110+(i*97)%430,742+(i*47)%111) for i in range(22)]
    for a,b in [(0,6),(1,4),(4,13),(3,17),(6,16),(8,18),(12,19),(15,21),(2,7),(10,15)]:
        s.line(*pts[a],*pts[b],color='purple',sw=1.3,dash='4 5')
    for i,(xx,yy) in enumerate(pts):s.circle(xx,yy,4+(i%3),fill=['blue','teal','purple'][i%3],opacity=.75)
    s.ellipse(381,797,108,53,fill='none',stroke='purple',sw=2,dash='6 5')
    label(s,327,902,'関係の模式図であり、個別作品の格納庫ではない',18,'muted',anchor='middle')
    s.rect(631,718,318,57,fill='paper',stroke='purple',r=9)
    label(s,790,754,'生成条件・制約',22,'purple','bold','middle')
    s.line(790,775,790,805,color='purple',arrow=True)
    s.path('M574 798 H607 V841 H646',stroke='purple',sw=2.4,arrow=True)
    art(s,665,805,90,78,'rings','purple')
    label(s,855,839,'新しい表現',24,'purple','bold','middle')
    label(s,855,871,'を生成する',20,'ink',anchor='middle')
    s.footer('理論的拡張｜三つの形式は排他的な発展段階ではない。')
    return s


def figure14():
    s=SVG(14,'実現した文化史から、可能な文化史へ','実際の系列と、条件を変えた仮説的系列を区別する。',height=860)
    label(s,520,175,'実際に成立した文化史',24,'ink','bold','middle')
    s.line(105,227,935,227,color='ink',sw=3)
    for k,xx in enumerate([105,312,520,727,935]):
        s.circle(xx,227,9,fill='ink')
        label(s,xx,268,f'作品 {k+1}',20,'ink',anchor='middle')
    s.line(520,284,520,325,color='muted',sw=2.5,arrow=True)
    s.rect(129,339,782,133,fill='blue_bg',stroke='blue',r=14)
    label(s,520,375,'歴史を生成した条件のモデル化',24,'blue','bold','middle')
    for k,t in enumerate(['技術','美学','影響関係','環境']):
        xx=153+k*188
        s.rect(xx,399,172,48,fill='paper',stroke='blue',r=7)
        label(s,xx+86,430,t,20,'ink',anchor='middle')
    s.line(520,472,520,531,color='blue',sw=2.5,arrow=True)
    s.circle(520,549,9,fill='blue')
    label(s,676,551,'一部の条件を変更',20,'teal')
    ends=[110,315,520,725,930]
    for k,xx in enumerate(ends):
        co='ink' if k==2 else 'teal'
        s.path(f'M520 549 C520 609 {xx} 590 {xx} 657',stroke=co,sw=2.7 if k==2 else 2.1,dash=None if k==2 else '7 7',arrow=True)
        if k!=2:
            s.path(f'M{xx} 658 L{xx-32} 706 M{xx} 658 L{xx+32} 706',stroke='teal',sw=1.7,dash='6 5')
            s.circle(xx-32,706,6,fill='teal');s.circle(xx+32,706,6,fill='teal')
        else:
            s.line(xx,658,xx,708,color='ink',sw=2.7);s.circle(xx,708,7,fill='ink')
    label(s,520,753,'実際の継続',18,'ink',anchor='middle')
    label(s,213,753,'別条件の系列',18,'teal',anchor='middle')
    label(s,827,753,'別条件の系列',18,'teal',anchor='middle')
    s.footer('理論的拡張｜生成結果は歴史的事実の証明ではなく、条件に基づく仮説である。')
    return s


def figure15():
    s=SVG(15,'原著全体の理論構造','六つの分析水準をたどり、映画の再定義へ進む。',height=1020)
    rows=[('存在形式','データ・モジュール','メディアは何として存在するか'),('アクセス形式','インターフェース','人間はどのように接触するか'),('操作形式','選択・変換・合成','何をどのように操作できるか'),('表象形式','イリュージョン・リアリズム','どのような現実が構成されるか'),('構成形式','データベース・空間','表現全体をどう組織するか'),('文化的帰結','映画という文化形式の再編','既存の文化はどう変容するか')]
    for k,(layer,concept,q) in enumerate(rows):
        yy=150+k*111
        col='blue' if k<5 else 'teal'
        s.circle(99,yy+41,31,fill=col+'_bg',stroke=col,sw=2)
        label(s,99,yy+50,f'{k+1:02}',24,col,'bold','middle')
        if k<5:s.line(99,yy+73,99,yy+107,color='line',arrow=True)
        s.rect(160,yy,818,91,fill='paper',stroke='line',r=12)
        s.rect(160,yy,7,91,fill=col,stroke='none',r=0)
        label(s,186,yy+29,f'第{k+1}章  {layer}',18,col,'bold')
        label(s,186,yy+64,concept,24,'ink','bold')
        label(s,966,yy+31,q,18,'muted',anchor='end')
    s.path('M99 779 V835 H160',stroke='teal',sw=2,dash='6 5',arrow=True)
    s.rect(160,839,818,110,fill='teal_bg',stroke='teal',r=12,dash='7 5')
    label(s,186,870,'現代への理論的拡張',18,'teal','bold')
    label(s,186,907,'生成条件・変化規則・可能な文化史',24,'ink','bold')
    label(s,186,933,'文化的表現を生み出す条件そのものを操作する',18,'muted')
    s.footer('解説のための構成｜章順に沿った読解の見取り図であり、各章が一方向の因果関係だけで結ばれることを意味しない。')
    return s


def figure16():
    s=SVG(16,'文化的レイヤーとコンピュータ的レイヤー','トランスコーディングは、二つの論理の相互作用である。',height=900)
    for yy,title,co,items in [(153,'文化的レイヤー','amber',['物語','ジャンル','構図','登場人物','時間','意味']),(561,'コンピュータ的レイヤー','blue',['データ構造','関数','アルゴリズム','変数','オブジェクト','インターフェース'])]:
        s.rect(55,yy,930,247,fill=co+'_bg',stroke=co,r=16)
        label(s,520,yy+41,title,27,co,'bold','middle')
        for k,t in enumerate(items):
            xx=81+(k%3)*303; y=yy+68+(k//3)*79
            s.rect(xx,y,272,58,fill='paper',stroke=co,r=9)
            label(s,xx+136,y+37,t,22,'ink',anchor='middle')
    s.line(241,415,241,545,color='amber',sw=3,arrow=True)
    s.line(801,545,801,415,color='blue',sw=3,arrow=True)
    label(s,196,465,'文化的慣習',18,'amber',anchor='end')
    label(s,196,492,'を設計へ',18,'amber',anchor='end')
    label(s,846,465,'計算の論理',18,'blue')
    label(s,846,492,'を文化へ',18,'blue')
    label(s,520,469,'相互変換・相互影響',24,'ink','bold','middle')
    label(s,520,503,'トランスコーディング',18,'muted',anchor='middle')
    s.footer('原著の図式化｜同じ対象を文化的な意味と計算機上の構造の両面から捉える。単なるファイル形式の変換ではない。')
    return s


def figure17():
    s=SVG(17,'モジュール性と再帰的な構造','全体に組み込まれた後も、構成要素を個別に扱える。',height=890)
    s.box(352,151,336,73,'Webサイト','',accent='teal',title_size=27)
    s.path('M520 224 V257 H192 V286 M520 257 V286 M520 257 H848 V286',stroke='line',sw=2)
    for xx,t in zip([65,393,721],['ページ A','ページ B','ページ C']):
        s.rect(xx,286,254,109,fill='blue_bg',stroke='blue',r=10)
        s.rect(xx+16,302,41,54,fill='paper',stroke='blue',r=3)
        for ky in [314,326,338]:s.line(xx+23,ky,xx+50,ky,color='blue',sw=1.8)
        label(s,xx+156,337,t,24,'blue','bold','middle')
        label(s,xx+127,378,'独立したページ',18,'muted',anchor='middle')
    s.path('M520 395 V431 H192 V462 M520 431 V462 M520 431 H848 V462',stroke='line',sw=2)
    for xx,t in zip([65,393,721],['テキスト','画像','映像']):
        s.rect(xx,462,254,112,fill='amber_bg',stroke='amber',r=10)
        label(s,xx+127,494,t,22,'amber','bold','middle')
    for yy,w in [(517,103),(531,145),(545,124)]:s.line(98,yy,98+w,yy,color='amber',sw=3)
    art(s,466,510,106,51)
    art(s,795,510,106,51)
    s.path('M838 521 L861 535 L838 550 Z',stroke='none',fill='paper')
    s.path('M520 574 V617',stroke='line',sw=2,arrow=True)
    for k in range(60):
        xx=376+(k%12)*24;yy=645+(k//12)*24
        s.rect(xx,yy,21,21,fill=['blue','teal','amber','purple','line'][(k*7+k//12)%5],stroke='none',r=1,opacity=.48+.12*(k%4))
    s.rect(363,632,313,146,fill='none',stroke='amber',r=9)
    label(s,520,809,'画素・数値データ',22,'ink','bold','middle')
    label(s,761,658,'拡大すると',18,'muted')
    label(s,761,687,'下位の構成単位が現れる',18,'muted')
    s.line(738,670,690,694,color='muted',sw=1.5,arrow=True)
    s.footer('原著の図式化｜サイト → ページ → メディア要素 → 数値データ。各階層で部分的な変更・交換が可能になる。')
    return s


def figure18():
    s=SVG(18,'コンテンツとインターフェースの分離','同じデータから、異なる関係を前景化する。',height=870)
    # A literal database cylinder rather than a generic box.
    s.path('M336 190 V269 C336 300 704 300 704 269 V190',fill='blue_bg',stroke='blue',sw=2)
    s.ellipse(520,190,184,31,fill='blue_bg',stroke='blue',sw=2)
    label(s,520,242,'同一のデータ',24,'blue','bold','middle')
    label(s,520,275,'A・B・C／日時／場所',18,'muted',anchor='middle')
    s.path('M520 303 V339 H196 V372 M520 339 V372 M520 339 H844 V372',stroke='line',sw=2,arrow=False)
    cols=[(46,'一覧','blue'),(370,'地図','teal'),(694,'年表','amber')]
    for xx,t,co in cols:
        s.rect(xx,372,300,335,fill='paper',stroke='line',r=12)
        s.rect(xx,372,300,48,fill=co+'_bg',stroke='none',r=12)
        s.rect(xx,396,300,24,fill=co+'_bg',stroke='none',r=0)
        label(s,xx+150,404,t,24,co,'bold','middle')
    for k,(t,yr) in enumerate([('A','1910'),('B','1930'),('C','1950')]):
        yy=452+k*78
        s.rect(64,yy,264,61,fill='blue_bg',stroke='none',r=6)
        s.circle(91,yy+29,17,fill='blue')
        label(s,91,yy+35,t,18,'paper','bold','middle')
        label(s,124,yy+24,yr+'年',18,'ink','bold')
        label(s,124,yy+48,'地点 '+str(k+1),18,'muted')
    # Street map, with the same A/B/C records.
    s.rect(387,438,266,248,fill='teal_bg',stroke='none',r=4)
    for d in ['M391 626 L645 472','M427 442 L427 682','M563 442 L563 682','M391 520 H649','M391 607 H649']:
        s.path(d,stroke='paper',sw=12)
    s.path('M397 667 Q486 612 489 552 T648 446',stroke='blue',sw=12,opacity=.2)
    for xx,yy,t in [(427,520,'A'),(563,480,'B'),(563,607,'C')]:
        s.path(f'M{xx} {yy+22} L{xx-11} {yy+2} A17 17 0 1 1 {xx+11} {yy+2} Z',fill='teal',stroke='paper',sw=2)
        label(s,xx,yy-1,t,18,'paper','bold','middle')
    # Timeline.
    s.line(746,443,746,674,color='amber',sw=3)
    for k,(t,yr) in enumerate([('A','1910'),('B','1930'),('C','1950')]):
        yy=465+k*91
        s.circle(746,yy,8,fill='amber')
        s.line(754,yy,777,yy,color='amber')
        s.rect(777,yy-24,195,60,fill='amber_bg',stroke='none',r=7)
        label(s,796,yy,yr+'年',18,'amber','bold')
        label(s,796,yy+24,'出来事 '+t,18,'ink')
    for xx,t in [(196,'項目と属性'),(520,'地理的な関係'),(844,'時間的な関係')]:
        label(s,xx,747,t,22,'ink','bold','middle')
    s.footer('原著の図式化｜A・B・C、日時、場所は説明用の架空データ。同じ内容でも、前景化される関係は表示形式によって変わる。')
    return s


def figure19():
    s=SVG(19,'大量生産と個別化','同一コピーの反復から、条件ごとに異なる版の構成へ。',height=910)
    panel(s,40,151,960,297,'工業社会｜大量生産','blue')
    s.box(384,214,272,54,'マスター原版','',accent='blue',title_size=22)
    s.path('M520 268 V293 H140 V318 M140 293 H900 V318 M330 293 V318 M520 293 V318 M710 293 V318',stroke='line',sw=2)
    for k in range(5):art(s,85+k*190,318,110,76,'circle','blue')
    label(s,520,426,'同じ原版から、同じ形のコピーを配布する',20,'muted',anchor='middle')
    panel(s,40,475,960,342,'ポスト工業社会｜個別化','teal')
    s.box(294,541,452,56,'データ＋生成・構成規則','',accent='teal',title_size=22)
    s.path('M520 597 V613 H140 V626 M140 613 H900 V626 M330 613 V626 M520 613 V626 M710 613 V626',stroke='line',sw=2)
    colors=['blue','teal','amber','purple','red']; kinds=['circle','square','triangle','rings','bars']
    for k in range(5):
        xx=85+k*190
        s.rect(xx-4,626,118,34,fill='bg',stroke='line',r=6)
        label(s,xx+55,649,f'条件 {chr(65+k)}',18,'ink',anchor='middle')
        s.line(xx+55,660,xx+55,677,color='line',arrow=True)
        art(s,xx,682,110,76,kinds[k],colors[k])
    label(s,520,796,'共通の仕組みから、利用者や条件に応じた異なる版を提示する',20,'muted',anchor='middle')
    s.footer('原著の図式化｜可変性と社会の生産・消費構造の対応を示す。個別化そのものが自由の増大を保証するわけではない。')
    return s


def figure20():
    s=SVG(20,'スクリーンの系譜','像の状態と、身体・表象空間の関係が変わる。',height=1060)
    rows=[('古典的スクリーン','絵画・写真','固定された空間を提示する。','観察者'),('動的スクリーン','映画','時間とともに変化する像を提示する。','観客'),('リアルタイムスクリーン','レーダー・監視装置','現在の状態を継続的に更新する。','監視者'),('インタラクティブスクリーン','コンピュータ','利用者の入力によって表示が変わる。','操作者'),('仮想現実','VR','身体運動と表象空間を接続する。','空間内の行為者')]
    for k,(t,ex,desc,role) in enumerate(rows):
        yy=150+k*166
        if k:s.line(58,yy-11,982,yy-11,color='line',sw=1)
        label(s,387,yy+32,t,24,'ink','bold')
        label(s,387,yy+66,ex,18,'blue','bold')
        label(s,387,yy+102,desc,20,'ink')
        label(s,387,yy+134,'利用者の位置：'+role,18,'muted')
        if k==0:
            s.rect(95,yy+11,228,125,fill='amber_bg',stroke='amber',r=2,sw=5)
            art(s,109,yy+25,200,97)
        elif k==1:
            s.rect(85,yy+4,248,141,fill='ink',stroke='ink',r=4)
            art(s,117,yy+15,184,84)
            for ry in [yy+115,yy+135]:
                for cx in range(112,317,33):
                    s.path(f'M{cx-10} {ry+8} V{ry} Q{cx} {ry-12} {cx+10} {ry} V{ry+8}',fill='blue',stroke='none')
        elif k==2:
            s.rect(85,yy+3,248,143,fill='ink',stroke='line',r=8)
            for r in [22,42,62]:s.circle(209,yy+74,r,fill='none',stroke='teal',sw=1.5,opacity=.8)
            s.line(146,yy+74,272,yy+74,color='teal',sw=1)
            s.line(209,yy+12,209,yy+136,color='teal',sw=1)
            s.path(f'M209 {yy+74} L209 {yy+12} A62 62 0 0 1 263 {yy+43} Z',fill='teal',stroke='none',opacity=.3)
            s.line(209,yy+74,263,yy+43,color='teal',sw=3)
            for xx,dy in [(187,45),(242,85),(217,119)]:s.circle(xx,yy+dy,4,fill='teal')
        elif k==3:
            s.rect(85,yy+3,248,127,fill='ink',stroke='line',r=8)
            s.rect(94,yy+12,230,109,fill='blue_bg',stroke='none',r=2)
            for xx,dy,ww,hh,co in [(111,28,117,67,'blue'),(183,54,125,57,'teal')]:
                s.rect(xx,yy+dy,ww,hh,fill='paper',stroke=co,r=3)
                s.rect(xx,yy+dy,ww,12,fill=co,stroke='none',r=1)
                for r in range(3):s.line(xx+11,yy+dy+25+r*11,xx+ww-12,yy+dy+25+r*11,color='line',sw=2)
            s.path(f'M199 {yy+130} V{yy+142} H176 M199 {yy+142} H239',stroke='ink',sw=5)
        else:
            s.circle(157,yy+54,33,fill='amber_bg',stroke='amber',sw=2)
            s.path(f'M115 {yy+144} Q114 {yy+91} 154 {yy+91} Q190 {yy+91} 195 {yy+144}',fill='blue_bg',stroke='blue',sw=2)
            s.rect(155,yy+35,62,33,fill='ink',stroke='blue',r=9,sw=2)
            s.line(124,yy+46,156,yy+48,color='ink',sw=7)
            s.path(f'M219 {yy+38} L318 {yy+16} V{yy+120} L219 {yy+67} Z',fill='teal_bg',stroke='teal',sw=1.5,dash='5 4')
            s.path(f'M232 {yy+100} L281 {yy+73} L322 {yy+110} M255 {yy+91} L299 {yy+119}',stroke='teal',sw=1.5)
            s.rect(269,yy+36,23,25,fill='teal',stroke='none',r=2,opacity=.5)
    s.footer('原著の図式化｜典型的な関係を比較した系譜であり、装置の厳密な発明年代順や一方向の置換を示すものではない。')
    return s


def figure21():
    s=SVG(21,'表象と制御の二重性','一つの画面が、世界を見せる機能と操作する機能を兼ねる。',height=870)
    s.rect(111,156,818,433,fill='paper',stroke='ink',r=13,sw=2)
    s.rect(111,156,818,40,fill='bg',stroke='none',r=13)
    for k in range(3):s.circle(136+20*k,176,5,fill='line')
    label(s,520,183,'コンピュータ画面',18,'muted',anchor='middle')
    art(s,132,211,776,251)
    # A few map-like information markers make the surface both image and UI.
    for xx,yy in [(349,388),(705,331)]:
        s.circle(xx,yy,12,fill='paper',stroke='blue',sw=3)
        s.circle(xx,yy,4,fill='blue')
    s.path('M349 388 Q516 412 705 331',stroke='blue',sw=3,dash='8 7')
    for xx,t,co in [(145,'戻る','blue'),(326,'拡大','blue'),(688,'移動','teal')]:
        s.rect(xx,490,157,55,fill=co+'_bg',stroke=co,r=8)
        label(s,xx+78,525,t,22,co,'bold','middle')
    s.line(511,516,651,516,color='line',sw=5)
    s.circle(580,516,11,fill='blue',stroke='paper',sw=2)
    label(s,580,566,'表示倍率',18,'muted',anchor='middle')
    # Outward routed callouts avoid crossing the illustration.
    s.path('M132 337 H71 V644 H282 V680',stroke='teal',sw=2.5,arrow=True)
    s.path('M908 517 H970 V644 H758 V680',stroke='blue',sw=2.5,arrow=True)
    s.rect(75,680,414,105,fill='teal_bg',stroke='teal',r=13)
    s.rect(551,680,414,105,fill='blue_bg',stroke='blue',r=13)
    label(s,282,720,'表象',27,'teal','bold','middle')
    label(s,282,758,'世界を見せる',22,'ink',anchor='middle')
    label(s,758,720,'制御',27,'blue','bold','middle')
    label(s,758,758,'世界を操作させる',22,'ink',anchor='middle')
    s.footer('原著の図式化｜画像内容と操作部は分離できる一方、同じ対象にアクセスする一つの経験の中で統合される。')
    return s


def figure22():
    s=SVG(22,'インタラクティブ性の神話','操作できることと、自由に考えられることを区別する。',height=920)
    panel(s,40,153,960,327,'文学・映画｜内的インタラクション','teal')
    book(s,89,230,122,95)
    s.box(380,224,280,57,'一つの表現','',accent='teal',title_size=24)
    for xx,t in [(250,'記憶'),(520,'連想'),(790,'解釈')]:
        s.path(f'M520 281 Q520 320 {xx} 353',stroke='teal',sw=2,dash='6 6',arrow=True)
        s.ellipse(xx,377,105,37,fill='teal_bg',stroke='teal',sw=1.6,dash='6 5')
        label(s,xx,385,t,24,'teal','bold','middle')
    for xx,yy in [(152,346),(317,315),(695,328),(908,398),(596,433)]:
        s.circle(xx,yy,6,fill='teal',opacity=.35)
    s.path('M250 377 Q163 366 152 346 M520 377 Q598 394 596 433 M790 377 Q884 377 908 398',stroke='teal',sw=1.3,dash='3 6')
    label(s,520,454,'受容者の内部で、記憶・連想・推論の関係が形成される',20,'muted',anchor='middle')
    panel(s,40,507,960,323,'コンピュータ｜外的インタラクション','blue')
    s.box(356,579,328,60,'インターフェース','',accent='blue',title_size=24)
    for k,(xx,t) in enumerate([(140,'選択肢 A'),(420,'選択肢 B'),(700,'選択肢 C')]):
        co='teal' if k==1 else 'line'
        s.path(f'M520 639 V664 H{xx+100} V690',stroke=co,sw=3 if k==1 else 1.7,arrow=True)
        s.rect(xx,696,200,64,fill='teal_bg' if k==1 else 'bg',stroke=co,r=9,sw=2.5 if k==1 else 1.5)
        label(s,xx+100,736,t,24,'teal' if k==1 else 'muted','bold' if k==1 else 'regular','middle')
    label(s,520,805,'用意された関係をたどる。選択空間そのものの変更とは異なる',20,'muted',anchor='middle')
    s.footer('原著の図式化｜従来の芸術にも認知的活動がある。ボタンやリンクの有無だけでは、経験の自由度を測れない。')
    return s


def figure23():
    s=SVG(23,'制作から選択へ','独創性は素材だけでなく、選び方・組み合わせ方にも存在する。',height=960)
    panel(s,40,152,960,291,'素材の直接制作を中心とする創作','blue')
    for k,t in enumerate(['構想','素材制作','構成','作品']):
        xx=89+k*245
        label(s,xx+70,238,t,24,'ink','bold','middle')
        if k<3:s.line(xx+143,306,xx+222,306,color='line',sw=2.5,arrow=True)
    # thought, paper and pencil, assembled tiles, finished image
    s.ellipse(159,298,58,43,fill='blue_bg',stroke='blue',sw=2)
    for xx,yy,rr in [(119,341,9),(104,359,5)]:s.circle(xx,yy,rr,fill='blue_bg',stroke='blue')
    s.circle(146,291,8,fill='blue');s.circle(172,302,12,fill='teal');s.circle(149,314,6,fill='amber')
    document(s,361,263,83,98)
    s.path('M429 350 L459 275 L469 279 L439 354 Z',fill='amber',stroke='amber')
    s.path('M429 350 L431 365 L439 354 Z',fill='ink',stroke='none')
    for xx,yy,co in [(604,269,'blue'),(648,269,'teal'),(604,314,'amber'),(648,314,'purple')]:s.rect(xx,yy,37,37,fill=co,stroke='none',r=4,opacity=.65)
    art(s,823,263,128,98)
    label(s,520,415,'素材そのものを作る行為を中心に、作品を組み立てる',20,'muted',anchor='middle')
    panel(s,40,471,960,400,'選択を中心とする創作','teal')
    labels=['素材','テンプレート','エフェクト','プリセット','ライブラリ','プラグイン']
    for k,t in enumerate(labels):
        xx=66+k*151
        s.rect(xx,541,138,63,fill='teal_bg',stroke='teal',r=8)
        label(s,xx+69,580,t,18,'teal','bold','middle')
    s.path('M520 605 V634 H159 V662',stroke='teal',sw=2.5,arrow=True)
    for k,t in enumerate(['選択','調整','組合せ','作品']):
        xx=89+k*245
        label(s,xx+70,694,t,24,'ink','bold','middle')
        if k<3:s.line(xx+144,755,xx+222,755,color='teal',sw=2.5,arrow=True)
    for xx,yy,co in [(108,716,'line'),(153,716,'teal'),(108,755,'line'),(153,755,'line')]:s.rect(xx,yy,34,31,fill='teal_bg' if co=='teal' else 'bg',stroke=co,r=4,sw=3 if co=='teal' else 1.5)
    s.path('M166 760 L170 786 L176 779 L185 789 L190 784 L180 773 L189 769 Z',fill='ink',stroke='paper',sw=1.4)
    for xx,cy in [(370,743),(405,768),(440,727)]:
        s.line(xx,716,xx,790,color='line',sw=3)
        s.rect(xx-9,cy-5,18,11,fill='teal',stroke='none',r=3)
    for xx,yy,co in [(607,725,'blue'),(638,742,'teal'),(667,725,'amber')]:s.rect(xx,yy,38,46,fill=co,stroke='paper',sw=2,r=4,opacity=.8)
    art(s,823,711,128,93)
    label(s,520,842,'素材・処理・パラメータを選び、組み合わせて作品を構成する',20,'muted',anchor='middle')
    s.footer('原著の図式化｜二つの制作方法は併存する。「直接制作が消滅した」という一方向の置換を示すものではない。')
    return s


def figure24():
    s=SVG(24,'前衛芸術の技法が、標準機能になる','表現上の操作とソフトウェア上の操作の構造的対応。',height=900)
    label(s,270,170,'芸術的な技法',24,'amber','bold','middle')
    label(s,772,170,'ソフトウェアの機能',24,'blue','bold','middle')
    rows=[('コラージュ','コピー＆ペースト'),('フォトモンタージュ','レイヤー合成'),('反復・循環','ループ処理'),('引用・流用','素材ライブラリ'),('変形・歪曲','変形フィルター')]
    for k,(a,b) in enumerate(rows):
        yy=200+k*116
        s.rect(51,yy,412,95,fill='amber_bg',stroke='amber',r=10)
        s.rect(578,yy,412,95,fill='blue_bg',stroke='blue',r=10)
        s.line(480,yy+47,560,yy+47,color='line',sw=2.5,arrow=True)
        label(s,202,yy+56,a,22,'ink','bold')
        label(s,728,yy+56,b,22,'ink','bold')
        if k==0:
            s.rect(85,yy+19,50,43,fill='amber',stroke='paper',r=1,opacity=.75)
            s.path(f'M111 {yy+72} L108 {yy+37} L157 {yy+25} L160 {yy+63} Z',fill='teal',stroke='paper',sw=2)
            document(s,618,yy+15,45,55);document(s,636,yy+28,45,55)
        elif k==1:
            art(s,80,yy+19,87,56)
            s.circle(126,yy+40,13,fill='amber',stroke='paper',sw=2)
            s.path(f'M106 {yy+74} Q126 {yy+47} 147 {yy+74}',fill='amber',stroke='paper',sw=2)
            for j,co in enumerate(['line','teal','blue']):
                s.path(f'M{615+j*6} {yy+44-j*11} L{651+j*6} {yy+28-j*11} L{686+j*6} {yy+44-j*11} L{651+j*6} {yy+61-j*11} Z',fill=co,stroke='paper',sw=2,opacity=.8)
        elif k==2:
            for j in range(3):s.circle(92+j*30,yy+47,12,fill='amber')
            s.path(f'M618 {yy+49} A35 28 0 1 1 675 {yy+69}',stroke='blue',sw=4,arrow=True)
            s.path(f'M675 {yy+69} A35 28 0 0 1 618 {yy+49}',stroke='blue',sw=4)
            s.rect(640,yy+39,20,20,fill='blue',stroke='none',r=4)
        elif k==3:
            book(s,82,yy+23,87,53)
            label(s,116,yy+52,'“ ”',27,'amber','bold','middle')
            for j in range(4):s.rect(616+j*17,yy+21+j%2*6,12,52-j%2*6,fill='blue' if j%2 else 'teal',stroke='none',r=1)
            s.line(607,yy+77,693,yy+77,color='ink',sw=3)
        else:
            for j in range(4):
                s.path(f'M{83+j*26} {yy+20} Q{111+j*17} {yy+47} {83+j*26} {yy+75}',stroke='amber',sw=1.6)
                s.path(f'M82 {yy+20+j*18} Q127 {yy+9+j*24} 164 {yy+20+j*18}',stroke='amber',sw=1.6)
            s.path(f'M613 {yy+23} H690 L660 {yy+51} V{yy+74} L642 {yy+81} V{yy+51} Z',fill='blue_bg',stroke='blue',sw=2.5)
    label(s,520,815,'実験的だった操作が、多くの利用者に使える機能になる',20,'ink','bold','middle')
    s.footer('原著の図式化｜対応関係の図であり、各機能が特定の芸術運動から直接発明されたという系譜の断定ではない。')
    return s


def generate_all(out_dir):
    out_dir=Path(out_dir)
    out_dir.mkdir(parents=True,exist_ok=True)
    for f in [figure13,figure14,figure15,figure16,figure17,figure18,figure19,figure20,figure21,figure22,figure23,figure24]:
        f().save(out_dir)


if __name__=='__main__':
    import sys
    generate_all(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'figures')
