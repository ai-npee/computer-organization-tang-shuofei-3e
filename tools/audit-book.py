"""Audit the editable LaTeX source and compiled PDF, without reading original scans."""
from pathlib import Path
import collections, hashlib, json, re, sys
import fitz
path=Path(sys.argv[1]);root=Path(__file__).resolve().parents[1];errors=[];q={};a={};figs=[];stack=[];cross=[];counts=collections.Counter();blanks=[];omissions=[]
for n in range(1,431):
    t=(root/'latex/pages'/f'p{n:03}.tex').read_text(encoding='utf-8-sig')
    if '\\TSBlankPage' in t:blanks.append(n)
    if '\\TSOmission{' in t:omissions.append(n)
    for line in t.splitlines():
        line=re.split(r'(?<!\\)%',line,maxsplit=1)[0]
        for m in re.finditer(r'\\begin\{(question|answer|questionfigure|answerfigure)\}\{([^}]+)\}(?:\{([^}]+)\})?|\\end\{(question|answer|questionfigure|answerfigure)\}',line):
            typ,key,x,close=m.groups()
            if typ:
                if typ in ('question','answer'):
                    dest=q if typ=='question' else a
                    if key in dest:errors.append(f'Duplicate {typ} {key}')
                    dest[key]=x
                else:figs.append((typ,key))
                counts[typ]+=1;stack.append((typ,key,n))
            elif not stack or stack[-1][0]!=close:errors.append(f'Unbalanced {close} at print {n}')
            else:
                k,key,start=stack.pop()
                if start!=n:cross.append((k,key,start,n))
if stack:errors.append('Unclosed semantic blocks')
if set(a)-set(q):errors.append('Answers without matching question')
if any(q.get(k)!=t for k,t in a.items()):errors.append('Question/answer type mismatch')
if any(k not in q for _,k in figs):errors.append('Figure without a question key')
if blanks!=[2,40,216,218,374,430]:errors.append(f'Unexpected true blank pages {blanks}')
with fitz.open(path) as d:
    names=d.resolve_names();toc=d.get_toc();links=collections.Counter();bitmaps=[];bounds=[];bad=[];uris=[]
    if len(d)!=437:errors.append(f'Expected 437 physical pages, got {len(d)}')
    for n in range(1,431):
        if names.get(f'ts.p.{n}',{}).get('page')!=n+6:errors.append(f'Wrong print anchor {n}')
    qq={k[5:] for k in names if k.startswith('ts.q.')}
    if qq!=set(q):errors.append('Missing or surplus question anchors')
    for i,page in enumerate(d):
        if page.get_images(full=True):bitmaps.append(i+1)
        for ln in page.get_links():
            k=ln['kind'];links[k]+=1
            if k==fitz.LINK_NAMED:
                n=ln.get('nameddest');y=names.get(n)
                if not y or not 0<=y.get('page',-1)<len(d) or y.get('page')!=ln.get('page'):bad.append((i+1,n))
            elif k==fitz.LINK_GOTO:
                if not 0<=ln.get('page',-1)<len(d):bad.append((i+1,'goto'))
            elif k==fitz.LINK_URI:uris.append((i+1,ln.get('uri')))
            else:bad.append((i+1,f'kind{k}'))
        if any(w[0]<-1 or w[1]<-1 or w[2]>page.rect.width+1 or w[3]>page.rect.height+1 for w in page.get_text('words')):bounds.append(i+1)
    for n in blanks:
        if n+6<len(d) and (d[n+6].get_text().strip() or d[n+6].get_drawings()):errors.append(f'Nonblank body on original blank {n}')
    if bitmaps:errors.append(f'Embedded bitmap pages {bitmaps}')
    if bounds:errors.append(f'Out of page text {bounds}')
    if bad:errors.append(f'Invalid links {bad}')
    if any(not 1<=t[2]<=len(d) for t in toc):errors.append('Invalid bookmark')
    want=collections.Counter(['https://github.com/ai-npee/computer-organization-tang-shuofei-3e','https://qm.qq.com/q/saxNRxmHaC','https://qm.qq.com/q/saxNRxmHaC'])
    if collections.Counter(u for i,u in uris if i==2)!=want:errors.append('Open information page links mismatch')
    report={'physical_pages':len(d),'printed_slots':430,'printed_nonblank':424,'true_blank_slots':blanks,'question_keys':len(q),'answer_keys':len(a),'questionfigure_blocks':counts['questionfigure'],'answerfigure_blocks':counts['answerfigure'],'cross_page_environments':len(cross),'bookmarks':len(toc),'named_destinations':len(names),'links':sum(links.values()),'external_links':uris,'bitmap_pages':bitmaps,'out_of_page_text':bounds,'omission_pages':omissions,'issues':errors,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
print(json.dumps(report,ensure_ascii=False,indent=2));path.with_suffix('.audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8');sys.exit(bool(errors))
