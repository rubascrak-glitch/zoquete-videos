import sys,re,json,urllib.parse as U;sys.path.insert(0,'/tmp/claude-0/s/748933060679/scratchpad')
A=sys.argv;sys.argv=['x'];exec(open('/tmp/claude-0/s/748933060679/scratchpad/comp.py').read().split("C=sys.argv")[0])
from concurrent.futures import ThreadPoolExecutor as T
Q=['historia animada curiosidad shorts','animacion datos curiosos shorts','sabias que animado shorts','en mi pueblo animacion shorts','inventos animados shorts','animated story shorts funny','animated facts shorts','stick figure animation facts shorts','historia real animada shorts','por qué animación curiosidades shorts']
def f(q):
    d=get('https://www.youtube.com/results?search_query='+U.quote(q)+'&sp=CAMSBAgEEAE%253D');o=[]
    for x in walk(d or {},'videoRenderer'):
        t=(x.get('lengthText')or{}).get('simpleText','');n=(x.get('viewCountText')or{}).get('simpleText','');r=((x.get('ownerText')or{}).get('runs')or[{}])[0]
        o.append((n,t,''.join(z['text'] for z in x['title']['runs'])[:80],r.get('text'),r.get('navigationEndpoint',{}).get('commandMetadata',{}).get('webCommandMetadata',{}).get('url'),(x.get('publishedTimeText')or{}).get('simpleText')))
    for x in walk(d or {},'shortsLockupViewModel'):o.append((x.get('accessibilityText','')[:140],'S'))
    return q,o
with T(3) as e:
    for q,o in e.map(f,Q):
        print('##',q,len(o))
        for x in o[:14]:print('  ',x)
