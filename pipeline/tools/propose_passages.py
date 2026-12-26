#!/usr/bin/env python3
"""python3 propose_passages.py <area folder> [out.json]   Lists what the reports of an area show as quotations and no passage holds yet,
with the text around it, for a reader to say which document the words belong to. It proposes; it decides nothing."""
import sys,sqlite3,json,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import passages as P
from lib import *
def pending(area,minimum=40):
    c=sqlite3.connect('file:'+BASE+'generated/marginalia.sqlite?mode=ro',uri=True)
    T=' ¶ '.join(x[0] for x in c.execute('SELECT text FROM passages')); done=set()
    for r in sorted({r for (j,) in c.execute('SELECT reports FROM batches') for r in json.loads(j) if r.startswith(area+'/') and os.path.isfile(ROOT+r)}):
        t,flat,L,_=P.spans(r)
        for x in L:
            if len(x)<minimum or x in T or x in done: continue
            done.add(x); i=flat.find(x); yield dict(report=r,text=x,before=flat[max(0,i-350):i] if i>=0 else '',after=flat[i+len(x):i+len(x)+120] if i>=0 else '')
if __name__=='__main__':
    L=[dict(n=i,**x) for i,x in enumerate(pending(sys.argv[1]))]
    if len(sys.argv)>2: write_json(sys.argv[2],L)
    print(len(L),'pending in',sys.argv[1])
