# uso: python3 -I copias.py "tema 1" "tema 2"  -> Shorts en español sobre cada tema, con visitas y fecha
import sys;C_=sys.argv[1:];sys.argv=['x']
exec(open('/home/user/taller-tmp/comp.py').read().split("C=sys.argv")[0])
from concurrent.futures import ThreadPoolExecutor as T
def f(q):
    r=[]
    for sp in ('EgIIBA==','EgIIBQ==',''):
        d=get('https://www.youtube.com/results?hl=es&gl=ES&search_query='+U.quote(q)+('&sp='+U.quote(sp) if sp else ''))
        for x in walk(d or {},'shortsLockupViewModel'):
            a=x.get('accessibilityText','');n=num(a)
            if n:r.append((int(n),x.get('entityId','')[-11:],a.split(' - repr')[0][:125]))
    return q,sorted(set(r),reverse=True)
with T(5) as e:
    for q,r in e.map(f,C_):
        print('==',q,len(r));[print('  ',*y) for y in r[:9]]
