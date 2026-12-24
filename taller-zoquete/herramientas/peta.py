import sys;sys.argv=['x']
exec(open('/home/user/taller-tmp/comp.py').read().split("C=sys.argv")[0])
from concurrent.futures import ThreadPoolExecutor as T
Q=['historia real animada shorts','historia real animación','curiosidades animadas shorts','la historia del hombre que','este hombre animación historia','cárcel animación shorts','desarmado','por qué shorts animación','ricks clips','ricks clips español','true story animated shorts','animated history shorts','prisoner animated shorts','this man animated story','why animated shorts explained','aeropuerto hombre vivió 18 años','man lived in airport 18 years','alcatraz escape animated','fuga de alcatraz animación']
def f(q):
    en=bool(re.search(r'true|animated|man lived|why',q));o=[]
    for sp in ('EgIIAw==','EgIIBA=='):
        d=get('https://www.youtube.com/results?hl=es&gl='+('US' if en else 'ES')+'&search_query='+U.quote(q)+'&sp='+U.quote(sp))
        for x in walk(d or {},'shortsLockupViewModel'):
            a=x.get('accessibilityText','');n=num(a)
            if n:
                h=re.search(r'hace (\d+) (hora|día|semana)',a);z=int(h[1])*{'hora':1,'día':24,'semana':168}[h[2]] if h else 9999
                o.append((n,z,a.split(' - repr')[0][:125],x.get('entityId','')[-11:],q))
    return o
s={}
with T(5) as e:
    for r in e.map(f,Q):
        for y in r:s.setdefault(y[3],y)
print(len(s))
print('--- mas vistos');[print(int(y[0]),y[3],y[2]) for y in sorted(s.values(),key=lambda y:-y[0])[:45]]
print('--- mas visitas por hora');[print(int(y[0]/max(y[1],1)),'/h',y[3],y[2]) for y in sorted(s.values(),key=lambda y:-y[0]/max(y[1],1))[:25]]
print('--- aeropuerto/alcatraz');[print(int(y[0]),y[3],y[2]) for y in s.values() if re.search('aeropuerto|airport|alcatraz',y[2],re.I)]
