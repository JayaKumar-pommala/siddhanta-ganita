"""Evidence-gated task updates. Run in ledger directory; no automatic promotions."""
import argparse,csv,json,os,tempfile
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
ROOT=Path(__file__).resolve().parent
P=ROOT/'MASTER_TASK_LEDGER.json'
STATUSES=('PENDING','PARTIAL','BLOCKED','COMPLETE','N/A')
def atomic(path,write):
    fd,tmp=tempfile.mkstemp(dir=path.parent);os.close(fd)
    try:
        with open(tmp,'w',encoding='utf-8-sig' if path.suffix=='.csv' else 'utf-8',newline='') as f:write(f)
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)
def export(d):
    def write(f):
        w=csv.DictWriter(f,fieldnames=list(d['tasks'][0]));w.writeheader();w.writerows(d['tasks'])
    atomic(ROOT/'MASTER_TASK_LEDGER.csv',write)
def main():
    p=argparse.ArgumentParser();p.add_argument('id',nargs='?');p.add_argument('status',nargs='?',choices=STATUSES);p.add_argument('--evidence');p.add_argument('--reason');p.add_argument('--cycle');p.add_argument('--revision',type=int);p.add_argument('--summary',action='store_true');args=p.parse_args()
    d=json.loads(P.read_text());tasks={r['id']:r for r in d['tasks']}
    if args.summary:
        print('Revision',d['revision']);print(dict(Counter(r['status'] for r in tasks.values())))
        for c in sorted({r['category'] for r in tasks.values()}):print(c,dict(Counter(r['status'] for r in tasks.values() if r['category']==c)))
        return
    if args.id not in tasks or not args.status or not args.evidence or not args.reason or args.revision is None:p.error('Specify valid id, status, --evidence, --reason and --revision; use --summary to inspect.')
    if args.revision!=d['revision']:p.error('Revision conflict: reload ledger before editing.')
    t=tasks[args.id];old=dict(t)
    if args.status in ('COMPLETE','N/A'):
        open_children=[r['id'] for r in tasks.values() if r['parent']==args.id and r['status'] not in ('COMPLETE','N/A')]
        if open_children:p.error(f'Open direct child tasks: {len(open_children)}. Close them with evidence first.')
    now=datetime.now(timezone.utc).isoformat();t.update(status=args.status,evidence=args.evidence,updated=now,blocker=args.reason if args.status=='BLOCKED' else '')
    if args.cycle:t['cycle']=args.cycle
    d['revision']+=1;d['history'].append({'revision':d['revision'],'timestamp':now,'id':args.id,'previous':old,'new':dict(t),'reason':args.reason})
    atomic(P,lambda f:json.dump(d,f,ensure_ascii=False,indent=2));export(d)
    print(f'{args.id}: {old["status"]} -> {t["status"]}; revision {d["revision"]}')
if __name__=='__main__':main()
