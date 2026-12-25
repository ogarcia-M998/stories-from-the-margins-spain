#!/usr/bin/env python3
"""Says whether a change makes the repository poorer.   python3 tools/no_worse.py [base, by default origin/main]
It compares the files here with those of another commit. The rule is in AGENTS.md: what is here may be corrected, completed and made clearer, never lost, cut or blurred.
  data/           no identifier may vanish (joined people stay in redirects), no field that had something may be left empty, no text may lose more than a fifth of its length, and nothing may rest on a weaker reading than before
  contributions/  no file may vanish and no batch may lose entries
  docs, prompts   no file may vanish or lose more than a fifth of its words
It cannot tell whether a new text is truer than the old one. That is for whoever reviews. Each line it prints must be put right, or explained in the pull request."""
import sys,os,subprocess,json,gzip,sqlite3,tempfile
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RANK=dict(image=5,blind_rereading=5,htr=4,ocr=4,study=3,catalogue=2,index=2,search=1)   # how near to the document
TEXTS={'persons':('name','label','summary_es','life_story_es','summary_en','life_story_en','not_to_confuse_with'),'events':('title_es','description_es','title_en','description_en'),'claims':('value','term'),'sources':('shelfmark','title'),'passages':('text',),'collectives':('description_es',)}
FIELDS={'persons':('sex','birth_from','death_from'),'events':('date_from','place_id','source_id','page'),'claims':('object','date_from','place_id','source_id','page','speaker'),'sources':('url','pares_id','date'),'passages':('source_id',),'collectives':('place_id',)}
def git(*a,text=True):
    r=subprocess.run(['git','-C',B,*a],capture_output=True,text=text); return r.stdout if not r.returncode else None
def shorter(a,b): return bool(a) and len(str(b or ''))<min(0.8*len(str(a)),len(str(a))-40)
def compare(old,new):
    """-> list of losses between two copies of the database"""
    bad=[]; cols=lambda c,t:{r[1] for r in c.execute(f'PRAGMA table_info({t})')}; moved=dict(new.execute('SELECT record_id,person_id FROM redirects')) if cols(new,'redirects') else {}
    for t in TEXTS:
        k=['id']+[x for x in TEXTS[t]+FIELDS[t]+('method',) if x in cols(old,t) and x in cols(new,t)]
        A={r[0]:dict(zip(k,r)) for r in old.execute(f'SELECT {",".join(k)} FROM {t}')}; Z={r[0]:dict(zip(k,r)) for r in new.execute(f'SELECT {",".join(k)} FROM {t}')}
        for i,a in A.items():
            z=Z.get(i)
            if not z:
                if i not in moved: bad.append(f'{t}: {i} is gone')
                continue
            for f in k[1:]:
                if f=='method':
                    if RANK.get(z[f],0)<RANK.get(a[f],0): bad.append(f'{i}: it rested on {a[f]} and now on {z[f]}')
                elif a[f] not in(None,'') and z[f] in(None,''): bad.append(f'{i}: {f} was "{str(a[f])[:60]}" and is empty')
                elif f=='label' and not a.get('name') and z.get('name') and str(a[f]).strip('[]') in str(z.get('not_to_confuse_with') or ''): pass   # a person without a name has got one, and the old description is kept
                elif f in TEXTS[t] and shorter(a[f],z[f]): bad.append(f'{i}: {f} went from {len(str(a[f]))} to {len(str(z[f]))} letters')
    return bad
def database(raw):
    f=tempfile.NamedTemporaryFile(suffix='.sqlite',delete=False); f.write(gzip.decompress(raw)); f.close(); return sqlite3.connect(f.name),f.name
def entries(t):
    try: d=json.loads(t)
    except ValueError: return {}
    return {k:len(v) for k,v in d.items() if isinstance(v,(list,dict))} if isinstance(d,dict) else {}
def main(base='origin/main'):
    names=git('ls-tree','-r','--name-only',base)
    if names is None: print(f'{base} is not here. Bring it with: git fetch origin main'); return 2
    bad=[]; gz='data/marginalia-public.sqlite.gz'; read=lambda p:open(os.path.join(B,p),encoding='utf-8').read()
    for p in names.splitlines():
        watched=p.endswith('.md') or p.startswith(('contributions/','docs/','prompts/','tools/'))
        if not os.path.exists(os.path.join(B,p)):
            if watched or p.startswith('data/'): bad.append(f'{p} is gone')
        elif watched and p.endswith(('.md','.json')):
            a,z=git('show',f'{base}:{p}'),read(p)
            if a==z: continue
            if p.endswith('.md') and len(z.split())<0.8*len(a.split()): bad.append(f'{p} went from {len(a.split())} to {len(z.split())} words')
            if p.endswith('.json') and p.startswith('contributions/'): bad+=[f'{p}: {k} went from {n} to {entries(z).get(k,0)} entries' for k,n in entries(a).items() if entries(z).get(k,0)<n]
    raw=git('show',f'{base}:{gz}',text=False); now=open(os.path.join(B,gz),'rb').read()
    if raw and raw!=now:
        (o,x),(n,y)=database(raw),database(now); bad+=compare(o,n); o.close(); n.close(); os.remove(x); os.remove(y); print('data/ has changed: only the program that makes the releases may do that')
    for x in bad: print('  POORER',x)
    print(f'{len(bad)} losses against {base}'); return int(bool(bad))
if __name__=='__main__': sys.exit(main(*sys.argv[1:2]))
