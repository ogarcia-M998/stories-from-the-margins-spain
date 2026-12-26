#!/usr/bin/env python3
"""Draws records at random to be read again on the document, without showing what the database says, and then compares.
  python3 tools/blind_sample.py draw <new file.csv> --predicate age --n 72 --seed 20261226 [--method ocr] [--source-type gazette] [--from 1870] [--to 1890]
  python3 tools/blind_sample.py compare <file.csv>
1. draw writes one row for each claim: whom it is about, what to read, shelfmark, page and link. It does not write our value. The same release, options and seed give the same rows.
2. Whoever reads opens the link and writes in the column "read" what the document says, or in "not_read" why it could not be read. No looking at the database before that.
   Commit the file at this point: it proves that the reading came before the comparison.
3. compare adds what the database says and whether it is the same.
Two AI models of one family can make the same mistake. So this is a comparison of two readings, never a proof that either is right: what it finds is where they differ.
The result goes in tools/comparisons.json, with who read and how many could not be read, and docs/UNCERTAINTY.md shows it."""
import sys,os,csv,re,random,argparse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import norm
import find as F
WHO=['order','claim','about','label','what_to_read','shelfmark','page','link','read','not_read']
def draw(a):
    if os.path.exists(a.file): sys.exit(f'{a.file} is already there: choose another name, so that nobody\'s reading is lost')
    where,args=["k.standing=1","k.made_by='reader'","s.url IS NOT NULL","k.predicate=?"],[a.predicate]
    for v,s in ((a.method,'k.method=?'),(a.source_type,'s.type=?'),(a.first,'k.date_from>=?'),(a.last,'k.date_from<?')):
        if v: where.append(s); args.append(v)
    rows=F.q(f"SELECT k.id,k.subject,x.label,k.predicate,s.shelfmark,k.page,s.url FROM claims k JOIN sources s ON s.id=k.source_id JOIN entities x ON x.id=k.subject WHERE {' AND '.join(where)} ORDER BY k.id",*args)
    if not rows: sys.exit('No claim fits')
    chosen=random.Random(a.seed).sample(rows,min(a.n,len(rows)))
    with open(a.file,'w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(WHO); [w.writerow([i,*r,'','']) for i,r in enumerate(chosen)]
    release=F.q("SELECT value FROM meta WHERE key='release'")[0][0]
    print(f'{len(chosen)} drawn from {len(rows)}, release {release}, seed {a.seed}. Write these figures in the report.')
def numbers(s): return re.findall(r'\d+',str(s or ''))
def result(ours,read,not_read):
    """'same', 'one of the two is less exact' (one gives a number and the other a range that holds it), 'differs' or 'not read'"""
    if not str(read or '').strip(): return 'not read' if str(not_read or '').strip() else 'not read, and no reason given'
    a,b=numbers(ours),numbers(read)
    if a or b:
        if a==b: return 'same'
        if a and b and len(a)!=len(b) and (set(a)<=set(b) or set(b)<=set(a)): return 'one of the two is less exact'
        return 'differs'
    return 'same' if norm(str(ours or ''))==norm(read) else 'differs'
def compare(a):
    with open(a.file,newline='',encoding='utf-8') as f: rows=list(csv.DictReader(f))
    count={}
    for r in rows:
        k=F.q('SELECT COALESCE(value,(SELECT label FROM entities WHERE id=object)) FROM claims WHERE id=?',r['claim'])
        r['in_the_database']=k[0][0] if k else None; r['result']=result(r['in_the_database'],r['read'],r['not_read']) if k else 'this claim is no longer in the database'
        count[r['result']]=count.get(r['result'],0)+1
    with open(a.file,'w',newline='',encoding='utf-8') as f: w=csv.DictWriter(f,WHO+['in_the_database','result']); w.writeheader(); w.writerows(rows)
    for k,n in sorted(count.items(),key=lambda x:-x[1]): print(f'{n:5}  {k}')
def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); s=p.add_subparsers(dest='do',required=True)
    d=s.add_parser('draw'); d.add_argument('file'); d.add_argument('--predicate',required=True); d.add_argument('--n',type=int,required=True); d.add_argument('--seed',type=int,required=True); d.add_argument('--method'); d.add_argument('--source-type'); d.add_argument('--from',dest='first'); d.add_argument('--to',dest='last')
    s.add_parser('compare').add_argument('file'); a=p.parse_args(); (draw if a.do=='draw' else compare)(a)
if __name__=='__main__': main()
