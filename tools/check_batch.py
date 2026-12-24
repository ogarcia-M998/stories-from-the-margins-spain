#!/usr/bin/env python3
"""Checks a contribution.   python3 tools/check_batch.py contributions/<folder> [another folder…]
It reads every batch (*.json, except places.json) of the folder, with the reports that the batch names, which are looked for inside contributions/.
It says whether the batch is well formed and warns of what is unlikely. It cannot say whether it is true."""
import sys,os,glob,json,re
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.dirname(HERE)
os.environ['PROJECT_ROOT']=os.path.join(BASE,'contributions'); sys.path.insert(0,HERE)
import validate as VA, find
def files(arg):
    if os.path.isfile(arg): return [arg]
    return sorted(p for p in glob.glob(os.path.join(arg,'*.json')) if os.path.basename(p)!='places.json')
def places(p):
    """The coordinates of new places"""
    d=json.load(open(p,encoding='utf-8')); L=d.get('places') or []; bad=[]
    for x in L:
        lost=[k for k in('id','name','type','country','lat','lon','radius_km','coordinate_origin') if x.get(k) in(None,'')]
        if lost: bad.append(f'{x.get("id") or x.get("name")}: missing {", ".join(lost)}')
        if not re.fullmatch(r'L-[a-z0-9-]+',str(x.get('id'))): bad.append(f'{x.get("id")}: the identifier is L- and lower case letters, figures and hyphens')
        if not(isinstance(x.get('lat'),(int,float)) and isinstance(x.get('lon'),(int,float)) and -90<=x['lat']<=90 and -180<=x['lon']<=180): bad.append(f'{x.get("id")}: impossible coordinates')
    old={r[0] for r in find.db().execute('SELECT id FROM places')}; new={x.get('id') for x in L}
    for w,v in (d.get('wordings') or {}).items():
        i=v.get('id') if isinstance(v,dict) else v
        if i not in old|new: bad.append(f'"{w}" goes to {i}, which does not exist')
    return bad
def main(args):
    if not args: print(__doc__); return 2
    known=find.identifiers(); wrong=0
    for arg in args:
        F=files(arg)
        if not F: print(arg+': no batch here (a .json file)'); wrong=1
        for p in F:
            try: d=json.load(open(p,encoding='utf-8'))
            except Exception as x: print(f'{p}: unreadable JSON: {x}'); wrong=1; continue
            E,A=VA.validate(d,p,known); lost=[r for r in d.get('reports') or [] if not os.path.isfile(os.path.join(BASE,'contributions',str(r)))]
            E+=[f'reports: contributions/{r} is not there' for r in lost]
            print(f'{p}: {len(E)} errors, {len(A)} warnings | '+', '.join(f'{len(d.get(k) or [])} {k}' for k in('sources','persons','collectives','events','claims')))
            for n,L in(('ERROR',E),('warning',A)):
                for x in L: print('  '+n,x)
            shelves={k:s.get('shelfmark') for k,s in (d.get('sources') or {}).items() if s.get('shelfmark')}
            for k,s in shelves.items():
                for r in find.source_rows(s,exact=True): print(f'  note   sources.{k} is already here as {r["id"]}: see what we have with find.py show {r["id"]}')
            for k,x in (d.get('persons') or {}).items():
                if x.get('name'):
                    H=[r['id'] for r in find.person_rows(x['name'],exact=True) if r['id']!=x.get('id')]
                    if H: print(f'  note   persons.{k}, "{x["name"]}": that name is already on {", ".join(H[:5])}'+(' and others' if len(H)>5 else '')+'. The same person? find.py show')
            wrong|=bool(E)
        q=os.path.join(arg,'places.json')
        if os.path.isdir(arg) and os.path.exists(q):
            b=places(q); print(f'{q}: {len(b)} errors'); [print('  ERROR',x) for x in b]; wrong|=bool(b)
    return int(wrong)
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
