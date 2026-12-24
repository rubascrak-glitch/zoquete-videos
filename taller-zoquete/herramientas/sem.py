# Shorts subidos esta semana, por visitas
import sys;sys.argv=['x']
exec(open('/home/user/taller-tmp/comp.py').read().split("C=sys.argv")[0])
from concurrent.futures import ThreadPoolExecutor as T
Q=['en mi pueblo animacion','en este pueblo shorts','animacion humor español shorts','curiosidades animadas shorts','sabias que animacion','historia curiosa animada','carcel historia animada shorts','por que shorts curiosidades','dibujos animados humor shorts español','navidad animacion humor shorts','navidad en mi pueblo','nochevieja uvas shorts','reyes magos shorts humor','storytime animado español','simpy en mi pueblo','ricks clips','desarmado shorts','gta 6 shorts español']
def f(q):
    o=[]
    for sp in ('CAMSBAgDEAE=','EgIIAw=='):
        d=get('https://www.youtube.com/results?hl=es&gl=ES&search_query='+U.quote(q)+'&sp='+U.quote(sp))
        if not d:o.append((0,'SIN DATOS',q,''));continue
        for x in walk(d,'shortsLockupViewModel'):
            a=x.get('accessibilityText','');n=num(a)
            if n:o.append((n,a[:120],q,x.get('entityId','')[-11:]))
        for v in walk(d,'videoRenderer'):
            t=''.join(r['text'] for r in v.get('title',{}).get('runs',[]));w=v.get('viewCountText',{}).get('simpleText','');p=v.get('publishedTimeText',{}).get('simpleText','');l=v.get('lengthText',{}).get('simpleText','');c=''.join(r['text'] for r in v.get('ownerText',{}).get('runs',[]))
            n=re.sub(r'\D','',w)
            if n:o.append((int(n),f'{t[:80]} | {c} | {p} | {l}',q,v.get('videoId')))
    return o
with T(5) as e:R=[y for x in e.map(f,Q) for y in x]
s=set();k=0
for r in sorted(R,reverse=True):
    if r[3] in s:continue
    s.add(r[3]);k+=1
    if k<=90:print(int(r[0]),r[1],'<',r[2])
print(len(R),len(s))
