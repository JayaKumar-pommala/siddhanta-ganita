"""Local read-only browser workbench for Siddhanta Ganita, Revision 12."""
import argparse,csv,json,collections,ast,re,webbrowser
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import urlsplit,parse_qs,unquote
from .calculators import metadata,run
ROOT=Path(__file__).resolve().parent.parent
APP=ROOT/'application'

def readcsv(p):
    with (ROOT/p).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
LEDGER=readcsv('shared/dossiers/master-ledger/MASTER_TASK_LEDGER.csv')
FORMULAS=readcsv('data/cycle15_r9_formula_mapping.csv')
for r in FORMULAS:
    cells=json.loads(r['register_cells']); r.update(cells)
    # Retain every original column; normalize heterogeneous source table headings for UI.
    r['display_rule']=next((cells[k] for k in ('Rule','Procedure','Original or supplementary procedure','Locus / rule','Locus','Loci','Locus / status','Verse','Interval') if cells.get(k)),r['heading'])
    r['display_formula']=' · '.join(v for k,v in cells.items() if any(t in k.lower() for t in ('formula','arithmetic','operation','result','procedure')) and k not in ('Original or supplementary procedure','Procedure')) or 'See original record'
    r['display_source']=' · '.join(v for k,v in cells.items() if k in ('Basis','Source','Locus','Loci','Locus / status','Locus / rule','Verse'))
EXAMPLES=[r for r in LEDGER if r['category']=='historical_example']
EXAMPLE_CHECKS=collections.defaultdict(list)
for f in ('cycle15_exact_examples.csv','cycle15_r7_example_subcases.csv','cycle15_r8_example_subcases.csv','cycle15_r9_examples.csv'):
    for r in readcsv('data/'+f):
        ids=re.findall(r'(?:E-\d{3}-\d{2}|Z47-[12]|F-175-MS229-24)',r.get('parent','')+' '+r.get('example_ids',''))
        for i in set(ids): EXAMPLE_CHECKS[i].append(dict(r,record_file=f))
LOCI=readcsv('research/lilavati/verse_ledger.csv')
BYLOC=collections.defaultdict(list)
for r in LEDGER: BYLOC[r['parent']].append(r)
CROSS=collections.defaultdict(list)
for f in ('lilavati_r10_source_crosswalk.csv','lilavati_r11_crosswalk.csv','lilavati_r12_crosswalk.csv'):
    for r in readcsv('data/'+f): CROSS[r['locus']].append(dict(r,record_file=f))
PROOFS=[]
for f in ('lilavati_r10_math_proofs.csv','lilavati_r11_proofs.csv'):
    PROOFS.extend(dict(r,record_file=f) for r in readcsv('data/'+f))
DOCS=json.loads((APP/'library/index.json').read_text(encoding='utf-8'))
# Cache source texts for corpus search; no remote search.
TEXTS={d['path']:(ROOT/d['path']).read_text(encoding='utf-8',errors='replace') for d in DOCS}
FILES=[{'path':p.relative_to(ROOT).as_posix(),'size':p.stat().st_size} for p in sorted(ROOT.rglob('*')) if p.is_file() and not any(x in p.relative_to(ROOT).parts for x in ('__pycache__','application','.git'))]
CALLABLES=[]
for p in sorted((ROOT/'src').glob('*.py')):
    if p.name.startswith('_'): continue
    for node in ast.parse(p.read_text(encoding='utf-8')).body:
        if isinstance(node,ast.FunctionDef) and not node.name.startswith('_'):
            CALLABLES.append({'name':node.name,'module':p.stem,'path':p.relative_to(ROOT).as_posix(),'line':node.lineno,'description':ast.get_docstring(node) or '', 'signature':node.name+'('+ast.unparse(node.args)+')'})
META=metadata()
SUMMARY={'ledger':len(LEDGER),'counts':dict(collections.Counter(r['status'] for r in LEDGER)), 'loci':len(LOCI),'formulas':len(FORMULAS),'examples':len(EXAMPLES),'example_complete':sum(r['status']=='COMPLETE' for r in EXAMPLES),'documents':len(DOCS),'calculators':len(META),'callables':len(CALLABLES),'files':len(FILES),'validation':json.loads((ROOT/'data/lilavati_r12_validation.json').read_text())}

class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT),**kw)
    def json(self,x,status=200):
        b=json.dumps(x,ensure_ascii=False).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(b)
    def end_headers(self):
        self.send_header('X-Content-Type-Options','nosniff');self.send_header('Referrer-Policy','no-referrer');super().end_headers()
    def do_GET(self):
        u=urlsplit(self.path); p=unquote(u.path); q=parse_qs(u.query)
        if p=='/': self.path='/application/index.html'; return super().do_GET()
        if p.startswith('/api/'):
            name=p[5:]; query=q.get('q',[''])[0].casefold().strip()[:200]
            tables={'loci':LOCI,'formulas':FORMULAS,'examples':EXAMPLES,'ledger':LEDGER,'proofs':PROOFS,'documents':DOCS,'files':FILES,'callables':CALLABLES,'calculators':META}
            if name=='summary': return self.json(SUMMARY)
            if name=='locus':
                key=q.get('id',[''])[0]; row=next((r for r in LOCI if r['id']==key),None)
                return self.json({'locus':row,'tasks':BYLOC[key],'crosswalk':CROSS[key]}) if row else self.json({'error':'Unknown locus'},404)
            if name in ('formula','example'):
                key=q.get('id',[''])[0]; source=FORMULAS if name=='formula' else EXAMPLES
                row=next((r for r in source if r['id']==key),None)
                if row is None: return self.json({'error':'Unknown record'},404)
                return self.json({'record':row,'checks':EXAMPLE_CHECKS[key] if name=='example' else [],'ledger':next((r for r in LEDGER if r['id']==key),None)})
            if name=='search':
                if not query: return self.json([])
                matches=[]
                for d in DOCS:
                    txt=TEXTS[d['path']]; j=txt.casefold().find(query)
                    if j>=0: matches.append(dict(d,snippet=txt[max(0,j-110):j+len(query)+150]))
                return self.json(matches)
            if name in tables:
                rows=tables[name]
                if query: rows=[r for r in rows if query in json.dumps(r,ensure_ascii=False).casefold()]
                status=q.get('status',[''])[0]
                if status: rows=[r for r in rows if r.get('status')==status]
                return self.json(rows)
            return self.json({'error':'Unknown endpoint'},404)
        # Only local snapshot files; no directory listing or traversal.
        try: path=(ROOT/p.lstrip('/')).resolve(); path.relative_to(ROOT)
        except ValueError: return self.send_error(403)
        if not path.is_file() or '__pycache__' in path.parts or path.suffix in ('.pyc',): return self.send_error(404)
        return super().do_GET()
    def do_POST(self):
        if self.path!='/api/calculate': return self.json({'error':'Unknown endpoint'},404)
        # Reject browser cross-origin POST; no CORS and JSON only.
        origin=self.headers.get('Origin'); host=self.headers.get('Host','')
        if host.split(':')[0] not in ('127.0.0.1','localhost'): return self.json({'error':'Local host only'},403)
        if origin and origin not in ('http://'+host,): return self.json({'error':'Cross-origin request denied'},403)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=12000: raise ValueError('Request size invalid')
            if self.headers.get_content_type()!='application/json': raise ValueError('Expected JSON request')
            x=json.loads(self.rfile.read(size)); return self.json(run(x['id'],x['args'],x['kwargs']))
        except (ValueError,TypeError,KeyError,ArithmeticError,RuntimeError,IndexError) as e: return self.json({'error':str(e)},400)

def main():
    p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8765);p.add_argument('--no-browser',action='store_true');a=p.parse_args()
    server=ThreadingHTTPServer(('127.0.0.1',a.port),Handler); url=f'http://127.0.0.1:{server.server_port}'
    print('Siddhanta Ganita research workbench:',url,flush=True)
    if not a.no_browser: webbrowser.open(url)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
if __name__=='__main__':main()
