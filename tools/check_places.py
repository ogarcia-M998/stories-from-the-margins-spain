#!/usr/bin/env python3
"""Compares the coordinates of our places with a gazetteer.
  python3 tools/check_places.py <folder with cities.json and admin2.json> <new file.json>
The gazetteer is GeoNames (CC BY 4.0), as the package cities.json gives it: https://registry.npmjs.org/cities.json/-/cities.json-1.1.67.tgz
A place is taken as found only if the gazetteer has a town with the same name in the same province (outside Spain, in the same country) and either it lies within 5 km
of ours, or there is only one of that name. Only cities, towns, villages, hamlets and ports are looked for. Nothing is changed: the result is a file with the proposed coordinates."""
import sys,os,json,re,math,unicodedata,collections
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import find as F
COUNTRY={'España':'ES','Francia':'FR','Italia':'IT','Portugal':'PT','México':'MX','Perú':'PE','Colombia':'CO','Venezuela':'VE','Panamá':'PA','Chile':'CL','Marruecos':'MA','Argelia':'DZ','Filipinas':'PH','Guatemala':'GT','Bélgica':'BE','Alemania':'DE'}
PROVINCE={'castellon':'castello','alava':'araba alava','baleares':'illes balears'}   # as the gazetteer writes them
NEAR=5
def plain(s): return ' '.join(re.sub(r'[^a-z0-9 ]',' ',''.join(x for x in unicodedata.normalize('NFD',(s or '').lower().replace("l'",'l ')) if unicodedata.category(x)!='Mn')).split())
def km(a,b,c,d): return 12742*math.asin(math.sqrt(math.sin(math.radians(c-a)/2)**2+math.cos(math.radians(a))*math.cos(math.radians(c))*math.sin(math.radians(d-b)/2)**2))
def gazetteer(folder):
    read=lambda n:json.load(open(os.path.join(folder,n),encoding='utf-8')); second={x['code']:re.sub(r'^(?:provincia|province) (?:de |da |of )?','',plain(x['name'])) for x in read('admin2.json')}; G=collections.defaultdict(list)
    for x in read('cities.json'):
        where=second.get(f"{x['country']}.{x['admin1']}.{x['admin2']}",'')
        for k in {plain(x['name'])}|{plain(y) for y in x['name'].split('/')}: G[x['country'],k].append((where,float(x['lat']),float(x['lng'])))
    return G
def main(a):
    if len(a)!=2: sys.exit(__doc__)
    G=gazetteer(a[0]); found={}; look={}; n=collections.Counter()
    for r in F.q("SELECT * FROM places WHERE checked=0 AND type IN ('city','town','village','hamlet','port') ORDER BY id"):
        country=COUNTRY.get(r['country']); hits=G.get((country,plain(re.sub(r'\(.*?\)','',r['name']))),[])
        if country=='ES': p=plain(r['province']); p=PROVINCE.get(p,p.removeprefix('a ')); hits=[h for h in hits if p and h[0]==p]
        if not hits: n['no town of that name in that province or country']+=1; continue
        far,(_,lat,lon)=min((km(r['lat'],r['lon'],h[1],h[2]),h) for h in hits)
        x=dict(name=r['name'],province=r['province'],lat=lat,lon=lon,before=[r['lat'],r['lon']],km=round(far,1))
        if far<=NEAR: found[r['id']]=x; n[f'within {NEAR} km']+=1
        elif len(hits)==1: look[r['id']]=x; n['farther, and only one of that name: look at each']+=1
        else: n['farther, and several of that name']+=1
    with open(a[1],'w',encoding='utf-8') as f: json.dump(dict(found=found,look_at_each=look),f,ensure_ascii=False,indent=1); f.write('\n')
    for k,v in n.most_common(): print(f'{v:5}  {k}')
if __name__=='__main__': main(sys.argv[1:])
