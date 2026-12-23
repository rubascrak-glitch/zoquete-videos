import re,json,subprocess,sys,statistics as st,urllib.parse as U
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36'
def get(u):
    s=subprocess.run(['curl','-sSL','-m','40','--compressed','-H','Accept-Language: es-ES,es','-H','Cookie: SOCS=CAI','-A',UA,u],capture_output=True,text=True,errors='replace').stdout
    m=re.search(r'var ytInitialData = (\{.*?\});</script>',s,re.S);return json.loads(m[1]) if m else None
def walk(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k:yield b
            yield from walk(b,k)
    elif isinstance(o,list):
        for b in o:yield from walk(b,k)
def num(t):
    m=re.search(r'(?:(\d[\d.,]*)\s)?(mil|mill[oó]n(?:es)?)?(?: de)? ?visualizaciones',t)
    if not m:return None
    a=m[1] or '1';x=float(a.replace('.','').replace(',','.'))
    return x*(1e3 if m[2]=='mil' else 1e6 if m[2] else 1)
C=sys.argv[1:]
print('## CANALES')
for h in dict.fromkeys(C):
    path=h if h.startswith(('@','channel/')) else '@'+h
    a=get(f'https://www.youtube.com/{path}/about');s=get(f'https://www.youtube.com/{path}/shorts')
    if not a: print(h,'no');continue
    i=next(walk(a,'aboutChannelViewModel'),{});v=[(num(x['accessibilityText']),x['accessibilityText'].split(', ')[0]) for x in walk(s or {},'shortsLockupViewModel') if x.get('accessibilityText')]
    v=[x for x in v if x[0]]
    print(h,'|',i.get('subscriberCountText'),'|',i.get('viewCountText'),'|',i.get('videoCountText'),'|',i.get('country'),'|',(i.get('joinedDateText')or{}).get('content'),'| n',len(v),'mediana',st.median([x[0] for x in v]) if v else None)
    for x in sorted(v,reverse=True)[:3]:print('     ',int(x[0]),x[1][:90])
