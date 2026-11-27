"""Make diagrams independent of installed fonts, retaining accessible labels.

Input text SVGs are kept in sources/svg/. Public SVGs use glyph paths and <use>
elements with figure-specific identifiers, safe to inline together in one HTML.
Requires fonttools; included subset fonts are sufficient for unchanged labels.
"""
from pathlib import Path
from copy import deepcopy
from functools import lru_cache
import json, os
import xml.etree.ElementTree as ET

NS='http://www.w3.org/2000/svg'
ET.register_namespace('',NS)
ROOT=Path(__file__).resolve().parents[1]

def q(name): return '{'+NS+'}'+name

def original_font(name):
    override=os.environ.get('MANOVICH_FONT_'+name.upper())
    return Path(override) if override else Path('/usr/share/fonts/opentype/noto')/f'NotoSansCJK-{name}.ttc'

def open_font(path):
    from fontTools.ttLib import TTFont
    return TTFont(path,fontNumber=0) if Path(path).suffix.lower() in ['.ttc','.otc'] else TTFont(path)

def load_font(bold=False):
    from fontTools.ttLib import TTFont
    name='Bold' if bold else 'Regular'
    bundled=ROOT/'fonts'/f'NotoSansJP-Diagram-{name}.otf'
    system=original_font(name)
    if bundled.exists(): return TTFont(bundled)
    if system.exists(): return open_font(system)
    raise FileNotFoundError(f'Font required: {bundled}. See REPOSITORY.md.')

def subset_fonts(source_dir):
    """Recreate the portable font subsets from available original Noto fonts."""
    from fontTools import subset
    from fontTools.ttLib import TTFont
    texts=''
    for svg in Path(source_dir).glob('fig-*.svg'):
        root=ET.parse(svg).getroot()
        texts+=''.join(''.join(x.itertext()) for x in root.iter(q('text')))
    target=ROOT/'fonts'; target.mkdir(exist_ok=True)
    for name in ['Regular','Bold']:
        sys=original_font(name)
        if not sys.exists(): continue
        font=open_font(sys)
        opts=subset.Options()
        opts.name_IDs=['*']; opts.name_legacy=True; opts.name_languages=['*']
        sub=subset.Subsetter(options=opts); sub.populate(text=texts)
        sub.subset(font)
        # OFL requires a distinct family name for redistributed modified fonts.
        family='Manovich Diagram Sans'
        for rec in font['name'].names:
            if rec.nameID in [1,4,6,16,17]:
                value={1:family,4:f'{family} {name}',6:f'ManovichDiagramSans-{name}',16:family,17:name}[rec.nameID]
                rec.string=value.encode(rec.getEncoding(),errors='replace')
        font.save(target/f'NotoSansJP-Diagram-{name}.otf')

class Outliner:
    def __init__(self):
        self.fonts={False:load_font(False),True:load_font(True)}
        self.cmaps={b:f.getBestCmap() for b,f in self.fonts.items()}
        self.glyphsets={b:f.getGlyphSet() for b,f in self.fonts.items()}
        self.path_cache={}

    def glyph(self,bold,char):
        from fontTools.pens.svgPathPen import SVGPathPen
        from fontTools.pens.boundsPen import BoundsPen
        cmap=self.cmaps[bold]
        if ord(char) not in cmap:
            raise ValueError(f'Missing glyph U+{ord(char):04X} {char!r}; recreate font subsets from originals')
        name=cmap[ord(char)]; key=(bold,name)
        if key not in self.path_cache:
            glyphset=self.glyphsets[bold]
            pen=SVGPathPen(glyphset); glyphset[name].draw(pen)
            bp=BoundsPen(glyphset); glyphset[name].draw(bp)
            advance=self.fonts[bold]['hmtx'][name][0]
            self.path_cache[key]=(pen.getCommands(),advance,bp.bounds)
        return name,self.path_cache[key]

    def convert(self,source,destination):
        source,destination=Path(source),Path(destination)
        root=ET.parse(source).getroot()
        prefix=source.stem.replace('-','')
        defs=root.find(q('defs'))
        if defs is None:
            defs=ET.Element(q('defs')); root.insert(0,defs)
        seen={}; labels=[]
        def visit(parent):
            for child in list(parent):
                if child.tag!=q('text'):
                    visit(child); continue
                if list(child): raise ValueError('Text source must use one text node per line')
                string=child.text or ''
                bold=child.get('font-weight','400') in ['700','bold','600']
                font=self.fonts[bold]; unit=font['head'].unitsPerEm
                size=float(child.get('font-size',22)); scale=size/unit
                x=float(child.get('x',0)); y=float(child.get('y',0))
                gs=[(c,*self.glyph(bold,c)) for c in string]
                total=sum(v[2][1] for v in gs)
                anchor=child.get('text-anchor','start')
                if anchor=='middle': x-=total*scale/2
                elif anchor=='end': x-=total*scale
                group=ET.Element(q('g'),{
                    'data-label':string,'aria-label':string,
                    'fill':child.get('fill','#19354a'),
                    'transform':f'translate({x:.4f} {y:.4f}) scale({scale:.6f} {-scale:.6f})',
                })
                if 'opacity' in child.attrib: group.set('opacity',child.get('opacity'))
                cursor=0; box=None
                for char,name,(path,advance,bounds) in gs:
                    if path:
                        key=(bold,name)
                        if key not in seen:
                            ident=f'{prefix}-glyph-{int(bold)}-{len(seen)}'
                            seen[key]=ident
                            ET.SubElement(defs,q('path'),{'id':ident,'d':path})
                        ET.SubElement(group,q('use'),{'href':'#'+seen[key],'x':str(cursor)})
                    if bounds:
                        bx0,by0,bx1,by1=bounds
                        bb=[x+(cursor+bx0)*scale,y-by1*scale,x+(cursor+bx1)*scale,y-by0*scale]
                        box=bb if box is None else [min(box[0],bb[0]),min(box[1],bb[1]),max(box[2],bb[2]),max(box[3],bb[3])]
                    cursor+=advance
                index=list(parent).index(child); parent.remove(child); parent.insert(index,group)
                labels.append({'text':string,'bbox':box,'size':size})
        visit(root)
        destination.parent.mkdir(parents=True,exist_ok=True)
        ET.ElementTree(root).write(destination,encoding='utf-8',xml_declaration=False)
        return {'figure':source.stem,'labels':labels,'size_bytes':destination.stat().st_size}

def main():
    import argparse
    parser=argparse.ArgumentParser(); parser.add_argument('--refresh-fonts',action='store_true')
    args=parser.parse_args()
    src=ROOT/'sources/svg'; out=ROOT/'figures'
    if args.refresh_fonts: subset_fonts(src)
    runner=Outliner(); report=[]
    for path in sorted(src.glob('fig-*.svg')):
        report.append(runner.convert(path,out/path.name))
    (ROOT/'sources/geometry.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'Outlined {len(report)} SVG figures')

if __name__=='__main__': main()
