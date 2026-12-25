#!/usr/bin/env python3
"""Posts a life story from bot/stories.tsv on X, chosen at random, with a link to the person's page.
  python3 bot/x_bot.py check                  is every story fit to post? 0 errors, or it says which are not
  python3 bot/x_bot.py show [N]               N stories at random, as they would appear (without N, all). Posts nothing
  python3 bot/x_bot.py fit                    people in the database whose story could be written next
  python3 bot/x_bot.py choose --log FILE      picks one that is not in FILE, writes it there and prints it
  python3 bot/x_bot.py send --log FILE        posts the last one in FILE. Needs the four X_… keys in the environment
No AI takes part when it runs: it only copies sentences already in stories.tsv. See bot/README.md."""
import sys,os,re,json,csv,time,hmac,base64,hashlib,secrets,datetime,argparse,urllib.request,urllib.error,random
from urllib.parse import quote
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(os.path.dirname(HERE),'tools'))
from find import q
SITE='https://stories-from-the-margins-spain-obse.vercel.app/es/persona/?id='
API='https://api.x.com/2/tweets'; LIMIT=280; LINK=23   # X counts every link as 23
KEYS=('X_API_KEY','X_API_SECRET','X_ACCESS_TOKEN','X_ACCESS_SECRET')
FIRST_HAND={'case_file','register','parish_entry','letter','royal_order','gazette','early_print'}
SECOND_HAND={'study','catalogue','search','index'}

def stories():
    with open(os.path.join(HERE,'stories.tsv'),encoding='utf-8',newline='') as f: return {r['id']:r['text'] for r in csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE)}
def compose(i,text): return f'{text}\n\n{SITE}{i}'
def weight(s):   # X counts most letters as 1, and emoji, … and other signs as 2
    return sum(1 if (c:=ord(x))<=4351 or 8192<=c<=8205 or 8208<=c<=8223 or 8242<=c<=8247 else 2 for x in s)
def length(text): return weight(text)+2+LINK

def why_not(i):
    """Reasons for not telling this life. Empty = the bot may tell it."""
    p=q('SELECT * FROM persons WHERE id=?',i)
    if not p: return ['not in the database']
    p=p[0]; out=[]
    C=q('SELECT k.method,k.evidence,k.status,k.date_from,k.date_to,s.type FROM claims k LEFT JOIN sources s ON s.id=k.source_id WHERE k.subject=? AND k.standing=1',i)
    if not p['name']: out.append('no name')
    if not p['life_story_es']: out.append('no life story written')
    if p['verification'] not in('image','reread'): out.append('not read on the image of the document')
    if p['disputed'] or any(c['status'] in('disputed','refuted','provisional') for c in C): out.append('something about them is disputed or provisional')
    if any(c['type'] and c['type'] not in FIRST_HAND for c in C) or any(c['method'] in SECOND_HAND for c in C): out.append('something rests on a study, a catalogue, an index or a search')
    if not any(c['evidence']=='transcribed' for c in C): out.append('no words copied from the document')
    if max((str(c['date_to'] or c['date_from'] or '')[:4] for c in C),default='')>'1900': out.append('after 1900')
    return out
def problems(i,text):
    out=why_not(i)
    if length(text)>LIMIT: out.append(f'{length(text)} characters, {LIMIT} is the most')
    if '@' in text: out.append('it mentions an account')
    if re.search(r'https?:|www\.|\w\.(com|org|net|es|app)\b',text): out.append('it already has a link')
    return out

def used(log):
    if not os.path.exists(log): return []
    with open(log,encoding='utf-8') as f: return [json.loads(l) for l in f if l.strip()]
def choose(S,log):
    left=sorted(set(S)-{r['id'] for r in used(log)})
    if not left: sys.exit('Every story has been posted. Write more in bot/stories.tsv')
    i=random.SystemRandom().choice(left)
    if e:=problems(i,S[i]): sys.exit(f'{i}: '+'; '.join(e))
    with open(log,'a',encoding='utf-8') as f: f.write(json.dumps({'id':i,'on':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')})+'\n')
    print(compose(i,S[i])); print(f'\n{len(left)-1} stories left after this one',file=sys.stderr)

def oauth(method,url,keys,nonce=None,stamp=None):
    """OAuth 1.0a header. A JSON body takes no part in the signature."""
    ck,cs,tk,ts=keys; e=lambda s:quote(str(s),safe='-._~')
    o={'oauth_consumer_key':ck,'oauth_nonce':nonce or secrets.token_hex(16),'oauth_signature_method':'HMAC-SHA1','oauth_timestamp':stamp or str(int(time.time())),'oauth_token':tk,'oauth_version':'1.0'}
    base='&'.join((method,e(url),e('&'.join(f'{e(k)}={e(v)}' for k,v in sorted(o.items())))))
    o['oauth_signature']=base64.b64encode(hmac.new(f'{e(cs)}&{e(ts)}'.encode(),base.encode(),hashlib.sha1).digest()).decode()
    return 'OAuth '+', '.join(f'{k}="{e(v)}"' for k,v in sorted(o.items()))
def send(S,log):
    if missing:=[k for k in KEYS if not os.environ.get(k)]: print('Missing keys: '+', '.join(missing)); sys.exit(3)
    i=used(log)[-1]['id']
    r=urllib.request.Request(API,json.dumps({'text':compose(i,S[i])}).encode(),{'Authorization':oauth('POST',API,[os.environ[k] for k in KEYS]),'Content-Type':'application/json','User-Agent':'stories-bot'},method='POST')
    try:
        with urllib.request.urlopen(r,timeout=60) as a: print('Posted: https://x.com/i/status/'+json.load(a)['data']['id'])
    except urllib.error.HTTPError as x:
        print(f'X answered {x.code}: {x.read().decode(errors="replace")[:1000]}')
        # 4xx = certainly not posted, so the story can go back. After a 5xx or a cut line nobody knows: it stays as used, rather than post it twice
        sys.exit(3 if x.code<500 else 1)

def main():
    a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('do',choices=('check','show','fit','choose','send')); a.add_argument('n',nargs='?',type=int); a.add_argument('--log')
    o=a.parse_args(); S=stories()
    if o.do in('choose','send') and not o.log: a.error('--log is needed')
    if o.do=='check':
        bad={i:e for i,t in S.items() if (e:=problems(i,t))}
        for i,e in bad.items(): print(f'{i}: '+'; '.join(e))
        print(f'{len(S)} stories, {len(bad)} with errors'); sys.exit(bool(bad))
    if o.do=='show':
        for i in random.sample(sorted(S),min(o.n or len(S),len(S))): print(compose(i,S[i])+f'\n[{length(S[i])}/{LIMIT}]\n')
    if o.do=='fit':
        for r in q('SELECT id,label,life_story_es FROM persons WHERE life_story_es IS NOT NULL ORDER BY label'):
            if r['id'] not in S and not why_not(r['id']): print(r['id'],r['label'],sep='\t')
    if o.do=='choose': choose(S,o.log)
    if o.do=='send': send(S,o.log)
if __name__=='__main__': main()
