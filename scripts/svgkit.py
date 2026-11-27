"""Small, explicit SVG drawing primitives. Coordinates use a 1040 px canvas.

All diagrams have independent layouts. This module shares typography and paint,
not the topology or the content of the diagrams.
"""
from pathlib import Path
from html import escape
import re

C = {
    'ink': '#19354a', 'muted': '#607589', 'line': '#9aabb8',
    'blue': '#356bba', 'teal': '#168878', 'amber': '#bb7c22',
    'purple': '#8059ae', 'red': '#c45a59', 'paper': '#ffffff',
    'bg': '#f4f7fa', 'blue_bg': '#eaf1fb', 'teal_bg': '#e7f4f0',
    'amber_bg': '#fcf2df', 'purple_bg': '#f1ebf8', 'red_bg': '#fbeeee',
}

NOTE_CLASSES = ('原著の図式化', '解説のための構成', '理論的拡張')
TITLE_MAX, SUBTITLE_MAX, FOOTER_MAX = 20, 36, 60

def col(value):
    return C.get(value, value)

def fmt(value):
    return f'{float(value):.3f}'.rstrip('0').rstrip('.')

class SVG:
    def __init__(self, num, title, subtitle='', height=700):
        self.num, self.title, self.subtitle = num, title, subtitle
        if len(title) > TITLE_MAX or '｜' in title:
            raise ValueError(f'FIG {num:02d}: title must be <= {TITLE_MAX} chars without ｜: {title!r}')
        if subtitle and (len(subtitle) > SUBTITLE_MAX or not subtitle.endswith('。')):
            raise ValueError(f'FIG {num:02d}: subtitle must be <= {SUBTITLE_MAX} chars and end with 。: {subtitle!r}')
        self.width, self.height = 1040, height
        self.parts, self.markers, self.labels = [], {}, []
        self.rect(0, 0, 1040, height, fill='paper', stroke='none', r=0)
        self.rect(0, 0, 1040, 130, fill='bg', stroke='none', r=0)
        self.rect(36, 28, 92, 32, fill='ink', stroke='none', r=7)
        self.text(82, 50, f'FIG {num:02d}', size=17, color='paper', weight='bold', anchor='middle')
        self.text(145, 50, 'THE LANGUAGE OF NEW MEDIA', size=15, color='muted')
        self.text(36, 94, title, size=30, weight='bold')
        if subtitle:
            self.text(38, 119, subtitle, size=16, color='muted')

    def add(self, raw_svg):
        self.parts.append(raw_svg)

    def _marker(self, color, start=False):
        color = col(color)
        key = (color, start)
        if key not in self.markers:
            ident = f'fig{self.num:02d}-arrow-{len(self.markers)}'
            if start:
                d, ref = 'M 8 0 L 0 4 L 8 8 Z', '1'
            else:
                d, ref = 'M 0 0 L 8 4 L 0 8 Z', '7'
            self.markers[key] = (ident, f'<marker id="{ident}" markerWidth="8" markerHeight="8" refX="{ref}" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="{d}" fill="{color}"/></marker>')
        return self.markers[key][0]

    def rect(self, x, y, w, h, fill='paper', stroke='line', r=12, sw=1.5, opacity=1, dash=None):
        dashattr = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" rx="{fmt(r)}" fill="{col(fill)}" stroke="{col(stroke)}" stroke-width="{fmt(sw)}" opacity="{fmt(opacity)}"{dashattr}/>')

    def text(self, x, y, txt, size=22, color='ink', weight='regular', anchor='start', line_height=None):
        txt = str(txt)
        line_height = size * 1.45 if line_height is None else line_height
        weight = '700' if weight in ('bold', 700, '700', 'semibold') else '400'
        for i, line in enumerate(txt.split('\n')):
            yy = y + i * line_height
            self.labels.append({'x': x, 'y': yy, 'text': line, 'size': size, 'anchor': anchor, 'weight': weight})
            self.add(f'<text x="{fmt(x)}" y="{fmt(yy)}" font-family="Manovich Diagram Sans, Noto Sans CJK JP, Noto Sans JP, sans-serif" font-size="{fmt(size)}" font-weight="{weight}" fill="{col(color)}" text-anchor="{anchor}">{escape(line)}</text>')

    def box(self, x, y, w, h, title, subtitle='', accent='blue', title_size=24):
        fill = f'{accent}_bg' if f'{accent}_bg' in C else 'bg'
        self.rect(x,y,w,h,fill=fill,stroke=accent)
        titles = str(title).split('\n')
        subs = str(subtitle).split('\n') if subtitle else []
        th = title_size * 1.35
        sh = 25
        height = len(titles)*th + (12 + len(subs)*sh if subs else 0)
        baseline = y+(h-height)/2 + title_size
        self.text(x+w/2,baseline,title,size=title_size,weight='bold',anchor='middle',line_height=th)
        if subs:
            self.text(x+w/2,baseline+len(titles)*th+8,subtitle,size=18,color='muted',anchor='middle',line_height=sh)

    def line(self,x1,y1,x2,y2,color='line',sw=2,dash=None,arrow=False,start_arrow=False):
        more = ''
        if arrow: more += f' marker-end="url(#{self._marker(color)})"'
        if start_arrow: more += f' marker-start="url(#{self._marker(color,True)})"'
        if dash: more += f' stroke-dasharray="{dash}"'
        self.add(f'<line x1="{fmt(x1)}" y1="{fmt(y1)}" x2="{fmt(x2)}" y2="{fmt(y2)}" stroke="{col(color)}" stroke-width="{fmt(sw)}" stroke-linecap="round"{more}/>')

    def path(self,d,stroke='line',fill='none',sw=2,dash=None,arrow=False,opacity=1):
        more = ''
        if arrow: more += f' marker-end="url(#{self._marker(stroke)})"'
        if dash: more += f' stroke-dasharray="{dash}"'
        self.add(f'<path d="{escape(d,quote=True)}" stroke="{col(stroke)}" fill="{col(fill)}" stroke-width="{fmt(sw)}" stroke-linecap="round" stroke-linejoin="round" opacity="{fmt(opacity)}"{more}/>')

    def circle(self,cx,cy,r,fill='blue',stroke='none',sw=1.5,opacity=1):
        self.add(f'<circle cx="{fmt(cx)}" cy="{fmt(cy)}" r="{fmt(r)}" fill="{col(fill)}" stroke="{col(stroke)}" stroke-width="{fmt(sw)}" opacity="{fmt(opacity)}"/>')

    def ellipse(self,cx,cy,rx,ry,fill='paper',stroke='line',sw=1.5,dash=None):
        more = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<ellipse cx="{fmt(cx)}" cy="{fmt(cy)}" rx="{fmt(rx)}" ry="{fmt(ry)}" fill="{col(fill)}" stroke="{col(stroke)}" stroke-width="{fmt(sw)}"{more}/>')

    def polyline(self,points,color='line',sw=2,arrow=False,dash=None):
        d = 'M '+' L '.join(f'{fmt(x)} {fmt(y)}' for x,y in points)
        self.path(d,stroke=color,sw=sw,arrow=arrow,dash=dash)

    def footer(self,txt):
        """Footer note: '<class>｜<what the figure shows and does not show>。'"""
        cls = txt.split('｜', 1)[0]
        if cls not in NOTE_CLASSES or len(txt) > FOOTER_MAX:
            raise ValueError(f'FIG {self.num:02d}: footer must start with one of {NOTE_CLASSES} and be <= {FOOTER_MAX} chars: {txt!r}')
        self.line(36,self.height-59,1004,self.height-59,color='#dae3eb',sw=1)
        self.text(38,self.height-30,txt,size=16,color='muted')

    def render(self):
        defs = ''.join(v[1] for v in self.markers.values())
        desc = '。'.join(l['text'] for l in self.labels)
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{self.height}" viewBox="0 0 1040 {self.height}" role="img" aria-labelledby="fig{self.num:02d}-title fig{self.num:02d}-desc"><title id="fig{self.num:02d}-title">FIG {self.num:02d} {escape(self.title)}</title><desc id="fig{self.num:02d}-desc">{escape(desc)}</desc><defs>{defs}</defs>'+''.join(self.parts)+'</svg>'

    def save(self,out_dir):
        out_dir=Path(out_dir)
        out_dir.mkdir(parents=True,exist_ok=True)
        target=out_dir/f'fig-{self.num:02d}.svg'
        target.write_text(self.render(),encoding='utf-8')
        return target
