#!/usr/bin/env python3
"""Pairs of persons who might be the same, for the identity phase. It decides nothing.
Blocking: same normalised name (any form) or same first two elements and a likeness, with compatible dates (<=70 years)
and no earlier decision. Writes audit/candidates.jsonl with the context of each person."""
import os,sys,json,sqlite3,collections,itertools,difflib,re
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
c=sqlite3.connect('file:'+os.path.join(B,'generated/marginalia.sqlite')+'?mode=ro',uri=True); c.row_factory=sqlite3.Row
P={r['id']:dict(r) for r in c.execute('select * from persons')}
STOP={'de','del','la','las','los','el','y','i','don','dona','doña','fray','sor','doctor','licenciado','maestre','mosen','san','santa'}
def tok(k): return [t for t in k.split() if t not in STOP and len(t)>1]
nom=collections.defaultdict(set)
for r in c.execute('select person_id,search_key from names'): nom[r[0]].add(r[1])
F=collections.defaultdict(list); fu=collections.defaultdict(set); lu=collections.defaultdict(set); rel=collections.defaultdict(list); gr=collections.defaultdict(set); of=collections.defaultdict(set); lo=collections.defaultdict(set)
no=set(); po={}
for h in c.execute('select * from claims'):
    d=h['subject']; lo[d].add((h['batch'] or '').rsplit('-',1)[0])
    if h['date_from']: F[d].append(int(h['date_from'][:4]))
    if h['source_id']: fu[d].add(h['source_id'])
    if h['place_text']: lu[d].add(h['place_text'])
    if h['predicate'] in('native_of','vecino_of'): lu[d].add(h['value'] or '')
    if h['predicate']=='group': gr[d].add(h['value'])
    if h['predicate']=='occupation': of[d].add(h['value'])
    if h['object'] in P and d in P:
        if h['predicate']=='not_same': no.add(frozenset((d,h['object'])))
        elif h['predicate']=='possibly_same': po[frozenset((d,h['object']))]=h['probability']
        else: rel[d].append(f"{h['predicate']} {P[h['object']]['label']}"); rel[h['object']].append(f"(theirs) {h['predicate']} {P[d]['label']}")
for r in c.execute("select data from decisions where type='not_same' and in_force=1"):
    ids=json.loads(r[0]).get('ids') or []
    for x in itertools.combinations(ids,2): no.add(frozenset(x))
blo=collections.defaultdict(set)
for p,ks in nom.items():
    for k in ks:
        t=tok(k)
        if len(t)>=2: blo[' '.join(t)].add(p); blo['~'+t[0][:4]+' '+t[-1][:4]].add(p); blo['~'+t[0][:4]+' '+t[1][:4]].add(p)
par={}
for b,ps in blo.items():
    if len(ps)>60: continue
    for a,z in itertools.combinations(sorted(ps),2):
        q=frozenset((a,z))
        if q in no or q in par: continue
        s=max(difflib.SequenceMatcher(None,' '.join(tok(x)),' '.join(tok(y))).ratio() for x in nom[a] for y in nom[z])
        if s<.86: continue
        if F[a] and F[z] and (min(F[z])-max(F[a])>70 or min(F[a])-max(F[z])>70): continue
        par[q]=s
for q in list(po):
    if len(q)==2: par.setdefault(q,1.0)   # if already joined, only one id is left
def punt(q,s):
    a,z=q; x=s*2
    x+=2*bool(fu[a]&fu[z])+1.5*bool(lu[a]&lu[z])+bool(gr[a]&gr[z])+.5*bool(of[a]&of[z])
    ra={re.sub(r'^\S+ |^\(suyo\) \S+ ','',v) for v in rel[a]}; rz={re.sub(r'^\S+ |^\(suyo\) \S+ ','',v) for v in rel[z]}; x+=3*bool(ra&rz)
    if F[a] and F[z]: x+=1.5*(max(min(F[a]),min(F[z]))-min(max(F[a]),max(F[z]))<=15)
    return x
def ficha(p): return {'id':p,'name':P[p]['label'],'dates':[min(F[p]),max(F[p])] if F[p] else None,'batches':sorted(lo[p]),'places':sorted(x for x in lu[p] if x)[:5],'groups':sorted(gr[p]),'occupation':sorted(x for x in of[p] if x)[:3],'kin':sorted(set(rel[p]))[:8],'summary':(P[p]['summary_es'] or '')[:260],'not_to_confuse_with':(P[p]['not_to_confuse_with'] or '')[:250]}
out=sorted(((punt(tuple(q),s),q,s) for q,s in par.items()),key=lambda z:-z[0])
with open(os.path.join(B,'audit/candidates.jsonl'),'w',encoding='utf-8') as f:
    for x,q,s in out:
        a,z=sorted(q); f.write(json.dumps({'points':round(x,1),'likeness':round(s,2),'possibly_same':po.get(q),'same_source':bool(fu[a]&fu[z]),'a':ficha(a),'b':ficha(z)},ensure_ascii=False)+'\n')
g=collections.Counter(); 
for x,q,s in out:
    a,z=sorted(q); g[tuple(sorted({(sorted(lo[a]) or ['?'])[0],(sorted(lo[z]) or ['?'])[0]}))]+=1
print(len(out),'pairs;',sum(x>=6 for x,_,_ in out),'with 6 points or more'); print(g.most_common(30))
