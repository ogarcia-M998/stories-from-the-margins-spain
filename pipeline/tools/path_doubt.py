#!/usr/bin/env python3
"""The doubt along a path of kinship between two people, as a range.
  python3 tools/path_doubt.py <person A> <person B> [--max 8]      identifiers P-…
Every step is a tie (a claim) and every person who joins several records is one more doubt (a decision). The low end multiplies all of them, as if each could fail by itself; the high end is the weakest of them, as if they stood or fell together.
A tie written in a source has NO estimate: it is shown as such and is not turned into a number, so the range is said to be over the doubts somebody estimated."""
import sys,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import sqlite3
KIN=('father_of','mother_of','spouse_of','sibling_of','relative_of')
def path(c,a,b,most=8):
    G=collections.defaultdict(list)
    for r in c.execute(f"SELECT id,subject,predicate,object,value,tie_kind,basis,probability,status,modality,speaker,source_id,subject_record,object_record FROM claims WHERE standing=1 AND object LIKE 'P-%' AND subject LIKE 'P-%' AND predicate IN {KIN}"):
        G[r['subject']].append((r['object'],r)); G[r['object']].append((r['subject'],r))
    for L in G.values(): L.sort(key=lambda x:(x[1]['basis']!='written',-(x[1]['probability'] or 100),x[1]['id']))
    P={a:None}; q=collections.deque([(a,0)])
    while q:
        x,n=q.popleft()
        if x==b or n==most: continue
        for y,r in G[x]:
            if y not in P: P[y]=(x,r); q.append((y,n+1))
    if b not in P: return None
    L=[]; x=b
    while P[x]: L.append((P[x][0],P[x][1],x)); x=P[x][0]
    return L[::-1]
def doubt(c,L):
    """-> (low, high, how many had an estimate, how many are written without one, joins used)"""
    E=[r['probability'] for _,r,_ in L if r['probability'] is not None]; W=sum(r['probability'] is None for _,r,_ in L); J=[]
    rec=lambda r,p:r['subject_record'] if r['subject']==p else r['object_record']
    for k,(x,r,y) in enumerate(L[:-1]):   # we arrive at y by one record and leave it by another
        u,v=rec(r,y),rec(L[k+1][1],y)
        if u!=v:
            M=collections.defaultdict(list)
            for d in c.execute("SELECT record_a,record_b,probability,decision_id FROM v_joins WHERE type='same_person'"): M[d[0]].append((d[1],d[2],d[3])); M[d[1]].append((d[0],d[2],d[3]))
            S={u:(100,[])}; q=[u]
            for z in q:
                for w,p,i in M[z]:
                    if w not in S: S[w]=(min(S[z][0],p or 95),S[z][1]+[i]); q.append(w)
            J.append((y,S.get(v,(95,[]))[0],S.get(v,(0,[]))[1])); E.append(J[-1][1])
    low=100.0
    for e in E: low*=e/100
    return (round(low),round(min(E)) if E else 100,len(E),W,J)
def main(a):
    if len(a)<2 or not all(re.fullmatch(r'P-[0-9a-f]{12}',x) for x in a[:2]): sys.exit(__doc__)
    c=sqlite3.connect('file:'+BASE+'generated/marginalia.sqlite?mode=ro',uri=True); c.row_factory=sqlite3.Row; name=lambda i:c.execute('SELECT label FROM entities WHERE id=?',(i,)).fetchone()[0]
    L=path(c,a[0],a[1],int(a[a.index('--max')+1]) if '--max' in a else 8)
    if L is None: print('no path of kinship that stands'); return 1
    for x,r,y in L: print(f'{name(r["subject"])} -- {r["predicate"]}{" ("+r["tie_kind"]+")" if r["tie_kind"] else ""} -> {name(r["object"])}   {r["basis"]}, '+(f'{r["probability"]:g}%' if r['probability'] is not None else 'no estimate')+f', {r["speaker"] or "speaker not recorded"}, {r["source_id"] or "no source: inferred"}, {r["id"]}')
    lo,hi,n,w,J=doubt(c,L)
    for p,e,ds in J: print(f'   {name(p)} is one person in two records: {e:g}% ({", ".join(dict.fromkeys(ds))})')
    print(f'{len(L)} steps. '+(f'Doubts with an estimate: {n}. Taken together: between {lo}% and {hi}%.' if n else 'No doubt was estimated: that is not certainty.')+(f' {w} ties are written in a source and nobody estimated them: they are not in the range.' if w else '')); return 0
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
