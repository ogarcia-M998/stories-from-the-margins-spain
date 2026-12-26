#!/usr/bin/env python3
"""Corrects one thing in every batch that holds it, keeps its identifier, and leaves a note of what changed.
  python3 tools/correct.py <identifier> <field>=<value> [<field>=<value> …] --cause <cause> --reason "<why>"
  python3 tools/correct.py F-0123456789ab shelfmark="AHN, Inquisición, leg. 1705, exp. 2" --cause entry --reason "Wrong number in the report"
  python3 tools/correct.py H-0123456789ab page=null --cause misreading --reason "The page belongs to another document"
<identifier>: F- source, H- claim, P- person, E- event, C- collective. Values are text; null empties the field; json:… gives a number, true, or a list.
Nothing is written unless every batch it touches is still valid. A passage (T-) is never corrected: give a better reading in a new passage. Then run build.py."""
import sys,os,datetime,copy
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; import vocabulary as V
from validate import validate
def main(a):
    if len(a)<2 or not re.fullmatch(r'[FHPEC]-[0-9a-f]{12}',a[0]): sys.exit(__doc__)
    i=a[0]; o={}; cause=reason=None; j=1
    while j<len(a):
        if a[j]=='--cause': cause=a[j+1]; j+=2
        elif a[j]=='--reason': reason=a[j+1]; j+=2
        elif '=' in a[j]: k,v=a[j].split('=',1); o[k]=None if v=='null' else json.loads(v[5:]) if v.startswith('json:') else v; j+=1
        else: sys.exit(f'not understood: {a[j]}')
    if not o or not reason or cause not in V.VOCAB['correction_cause']: sys.exit('Needed: a field=value, --reason, and --cause, one of '+', '.join(V.VOCAB['correction_cause']))
    if set(o)&{'id','key'}: sys.exit('identifiers and keys are never changed')
    out=[]; bad=[]; before={}; today=datetime.date.today().isoformat()
    import passages as PS
    for p in files('data/batches'):
        d=read_json(p); hit=[x for z in('sources','persons','events','collectives') for x in (d.get(z) or {}).values() if x.get('id')==i]+[h for h in d.get('claims') or [] if h.get('id')==i]
        if not hit: continue
        had=set(validate(d,p)[0])
        old=copy.deepcopy(hit[0])
        for x in hit:
            for k,v in o.items():
                before.setdefault(k,x.get(k))
                if v is None: x.pop(k,None)
                else: x[k]=v
        if hit[0]==old: continue
        if 'shelfmark' in o and old.get('shelfmark') and old['shelfmark'] not in PS.former()[i]: PS.former()[i].append(old['shelfmark'])   # the report still has the old one, and its words are good
        if not out:   # the note goes once, in the first batch
            d.setdefault('corrections',[]).extend({k:v for k,v in dict(about=i,what=k,before=None if before[k] is None else str(before[k]),after=None if v is None else str(v),cause=cause,reason=reason,corrected_on=today).items() if v is not None} for k,v in o.items() if before[k]!=v)
        E,_=validate(d,p); bad+=[f'{os.path.basename(p)}: {x}' for x in E if x not in had]   # what was wrong before, such as a report that is not on this computer, does not stop a correction
        out.append((p,d))
    if bad: print('NOTHING WAS CHANGED\n'+'\n'.join(bad[:20])); return 1
    if not out: print('NOTHING WAS CHANGED: '+('no batch holds '+i if not before else 'it already said that')); return 1
    for p,d in out: write_json(p,d)
    print(f'{i}: changed in {len(out)} batch(es): '+', '.join(os.path.basename(p)[:-5] for p,_ in out)+'. Now run build.py'); return 0
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
