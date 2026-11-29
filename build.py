"""Build one offline HTML from ARTICLE.md and SVG figures.

python build.py                           HTML only (stdlib)
python build.py --figures                 figures and HTML (fonttools)
python build.py --figures --refresh-fonts  update bundled subsets from Noto CJK
python build.py --dist                    also write dist/ (standalone HTML + figures zip)
python build.py --png                     also render figures/png/*.png (needs rsvg-convert)
"""
from pathlib import Path
import argparse, html, importlib, json, re, shutil, subprocess, sys, zipfile
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
SVGNS='{http://www.w3.org/2000/svg}'

def inline(text):
    text=html.escape(text)
    text=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'<a href="\2">\1</a>',text)
    text=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',text)
    return text

def regenerate_figures(refresh_fonts=False):
    sys.path.insert(0,str(ROOT/'scripts'))
    out=ROOT/'sources/svg'
    for module in ['figures_01_12','figures_13_24','figures_25_35','figures_36_40']:
        importlib.import_module(module).generate_all(out)
    from outline_svg import Outliner,subset_fonts
    if refresh_fonts: subset_fonts(out)
    runner=Outliner(); geometry=[]
    for svg in sorted(out.glob('fig-*.svg')):
        geometry.append(runner.convert(svg,ROOT/'figures'/svg.name))
    (ROOT/'sources/geometry.json').write_text(json.dumps(geometry,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'Generated {len(geometry)} diagrams: outlined and editable SVG')

def build():
    lines=(ROOT/'ARTICLE.md').read_text(encoding='utf-8').splitlines()
    body=[]; toc=[]; figures=[]; i=0; title=''
    while i<len(lines):
        line=lines[i].strip(); i+=1
        if not line: continue
        if line.startswith('# '):
            title=line[2:]; body.append('<header class="article-header"><p class="eyebrow">LEV MANOVICH · THE LANGUAGE OF NEW MEDIA</p><h1>'+inline(title)+'</h1><p class="edition">EDITION_PLACEHOLDER</p></header>'); continue
        if line.startswith('## '):
            name=line[3:]; ident='section-'+str(len(toc)+1)
            if toc: body.append('</section>')
            toc.append((ident,name)); body.append(f'<section aria-labelledby="{ident}"><h2 id="{ident}">'+inline(name)+'</h2>'); continue
        if m:=re.fullmatch(r'!\[(.*?)\]\((.*?)\)',line):
            label,path=m.groups(); target=(ROOT/path).resolve()
            if not target.is_relative_to(ROOT): raise ValueError('Figure outside project')
            svg=target.read_text(encoding='utf-8'); ident=target.stem; figures.append((ident,label))
            j=i
            while j<len(lines) and not lines[j].strip(): j+=1
            caption=label
            if j<len(lines) and lines[j].startswith('*FIG'):
                caption=lines[j].strip().strip('*'); i=j+1
            body.append(f'<figure id="{ident}" aria-labelledby="caption-{ident}"><div class="svg-wrap" tabindex="0" aria-label="{html.escape(label,quote=True)}">{svg}</div><figcaption id="caption-{ident}"><span>{inline(caption)}</span><button type="button" class="zoom-button" data-figure="{ident}" aria-label="{html.escape(label,quote=True)}を拡大">図を拡大 <span aria-hidden="true">↗</span></button></figcaption></figure>'); continue
        if line.startswith('*') and line.endswith('*'):
            body.append('<p class="caption">'+inline(line[1:-1])+'</p>'); continue
        paragraph=[line]
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','![')):
            paragraph.append(lines[i].strip()); i+=1
        body.append('<p>'+inline(' '.join(paragraph))+'</p>')
    if toc: body.append('</section>')
    chapterlinks=''.join(f'<li><a href="#{ident}">{inline(name)}</a></li>' for ident,name in toc)
    nav=f'<nav aria-label="記事内の目次" class="toc"><details open><summary>記事の目次</summary><ol>{chapterlinks}</ol></details></nav>'
    body.insert(2,nav)
    body[0]=body[0].replace('EDITION_PLACEHOLDER',f'{len(figures)}の図解で読む / 図版改訂版')
    css=(ROOT/'scripts/article.css').read_text(encoding='utf-8'); js=(ROOT/'scripts/article.js').read_text(encoding='utf-8')
    dialog='<dialog id="figure-dialog" aria-labelledby="dialog-title"><div class="dialog-toolbar"><h2 id="dialog-title">図を拡大</h2><label>表示倍率 <select id="zoom-level"><option value="fit">画面に合わせる</option><option value="1">100%</option><option value="1.5">150%</option><option value="2">200%</option></select></label><button id="dialog-close" type="button">閉じる ×</button></div><div id="dialog-viewport"><div id="dialog-content"></div></div></dialog>'
    result='<!doctype html>\n<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>'+html.escape(title)+'</title><style>'+css+'</style></head><body><a class="skip-link" href="#article">本文へ</a><div class="topbar"><a href="#article">ニューメディアの言語</a><a href="#section-1">記事を読む</a></div><main id="article">'+''.join(body)+'</main>'+dialog+'<script>'+js+'</script></body></html>'
    (ROOT/'index.html').write_text(result,encoding='utf-8')
    manifest=[]
    for ident,label in sorted(figures):
        src=ROOT/'sources/svg'/f'{ident}.svg'; elem=ET.parse(src).getroot()
        manifest.append({'id':int(ident.split('-')[1]),'title':label,'svg':f'figures/{ident}.svg','editable_svg':f'sources/svg/{ident}.svg','viewBox':elem.get('viewBox'),'labels':[t.text or '' for t in elem.iter(SVGNS+'text')]})
    (ROOT/'figures.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'HTML: {len(figures)} figures; {len(result.encode("utf-8")):,} bytes; all SVG/CSS/JS inline')

def render_png(width=2080):
    """Rasterize the public SVGs with rsvg-convert (librsvg) at 2x the canvas width."""
    tool=shutil.which('rsvg-convert')
    if not tool: sys.exit('rsvg-convert not found (brew install librsvg / apt install librsvg2-bin)')
    out=ROOT/'figures/png'; out.mkdir(parents=True,exist_ok=True)
    for svg in sorted((ROOT/'figures').glob('fig-*.svg')):
        subprocess.run([tool,'-w',str(width),'-o',str(out/(svg.stem+'.png')),str(svg)],check=True)
    print(f'PNG: {len(list(out.glob("fig-*.png")))} figures at {width}px wide in figures/png/')

def dist():
    """Write distributable files: the standalone HTML and a zip of the public SVG figures."""
    out=ROOT/'dist'; out.mkdir(exist_ok=True)
    shutil.copyfile(ROOT/'index.html',out/'manovich-language-of-new-media.html')
    with zipfile.ZipFile(out/'manovich-figures.zip','w',zipfile.ZIP_DEFLATED) as z:
        for svg in sorted((ROOT/'figures').glob('fig-*.svg')): z.write(svg,f'figures/{svg.name}')
        for png in sorted((ROOT/'figures/png').glob('fig-*.png')): z.write(png,f'figures/png/{png.name}')
        z.write(ROOT/'FIGURES.md','FIGURES.md'); z.write(ROOT/'figures.json','figures.json')
    for f in sorted(out.iterdir()): print(f'dist: {f.name} {f.stat().st_size:,} bytes')

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--figures',action='store_true'); parser.add_argument('--refresh-fonts',action='store_true'); parser.add_argument('--dist',action='store_true'); parser.add_argument('--png',action='store_true'); args=parser.parse_args()
    if args.figures: regenerate_figures(args.refresh_fonts)
    build()
    if args.png: render_png()
    if args.dist: dist()
