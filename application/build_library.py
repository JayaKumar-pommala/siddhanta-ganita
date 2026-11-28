"""Build pre-rendered dossiers and searchable index. Build-only: mistune, bs4."""
from pathlib import Path
import json, re, posixpath
from urllib.parse import urlsplit, unquote, quote
import mistune
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'application'/'library'
OUT.mkdir(exist_ok=True)
paths=sorted(p for p in ROOT.rglob('*.md') if 'application' not in p.relative_to(ROOT).parts)
known={p.relative_to(ROOT).as_posix() for p in paths}
md=mistune.create_markdown(escape=False,plugins=['table','strikethrough','task_lists'])
index=[]
for p in paths:
 rel=p.relative_to(ROOT).as_posix(); text=p.read_text(encoding='utf-8',errors='replace'); soup=BeautifulSoup(md(text),'html.parser')
 for bad in soup.find_all(['script','iframe','object','embed','form','style','link','meta']): bad.decompose()
 ids=set(); headings=[]
 for tag in soup.find_all(re.compile('^h[1-6]$')):
  title=tag.get_text(' ',strip=True); slug=re.sub(r'[^\w\-\s]','',title.lower(),flags=re.UNICODE); slug=re.sub(r'\s+','-',slug).strip('-'); orig=slug; k=1
  while slug in ids: slug=f'{orig}-{k}'; k+=1
  if not tag.get('id'): tag['id']=slug
  ids.add(tag['id']); headings.append(title)
 for t in soup.find_all(True):
  for a in list(t.attrs):
   if a.lower().startswith('on'): del t[a]
 for t in soup.find_all(['a','img']):
  attr='href' if t.name=='a' else 'src'; v=t.get(attr)
  if not v: continue
  parts=urlsplit(v)
  if parts.scheme:
   if parts.scheme not in ('http','https','mailto'): del t[attr]
   elif t.name=='a': t['target']='_blank'; t['rel']='noopener noreferrer'
   else: del t[attr]
   continue
  if parts.netloc: del t[attr]; continue
  if not parts.path: continue
  path=posixpath.normpath(posixpath.join(posixpath.dirname(rel),unquote(parts.path)))
  if path in known: target='/application/library/'+quote(path)+'.html'
  elif (ROOT/path).is_file() and not path.startswith('../'): target='/'+quote(path)
  else: continue
  t[attr]=target+('#'+parts.fragment if parts.fragment else '')
 title=headings[0] if headings else p.stem
 from html import escape
 dest=OUT/(rel+'.html'); dest.parent.mkdir(parents=True,exist_ok=True)
 dest.write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+escape(title)+'</title><link rel="stylesheet" href="/application/style.css"></head><body class="reader"><nav class="readerbar"><a href="/">← Research workbench</a><a href="/'+quote(rel)+'">Original Markdown</a></nav><article>'+str(soup)+'</article></body></html>',encoding='utf-8')
 index.append({'path':rel,'title':title,'url':'/application/library/'+quote(rel)+'.html','headings':headings,'size':p.stat().st_size})
(OUT/'index.json').write_text(json.dumps(index,ensure_ascii=False),encoding='utf-8')
print('Rendered',len(index),'documents')
