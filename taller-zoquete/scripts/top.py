import sys;A=sys.argv[1:];exec(open('/tmp/claude-0/s/748933060679/scratchpad/comp.py').read().split("C=sys.argv")[0])
from concurrent.futures import ThreadPoolExecutor as T
def f(h):
    s=get(f'https://www.youtube.com/@{h}/shorts');v=[(num(x['accessibilityText']),x['accessibilityText'].split(' visualiz')[0]) for x in walk(s or {},'shortsLockupViewModel') if x.get('accessibilityText')]
    return h,[x for x in v if x[0]]
with T(3) as e:
    for h,v in e.map(f,A):
        m=st.median([x[0] for x in v]) if v else 0
        print(f'## {h} | {len(v)} recientes | mediana {m:,.0f}')
        for x in sorted(v,reverse=True)[:11]:print(f'   {x[0]/1e6:7.2f}M x{x[0]/m:.1f} (hace {v.index(x)+1} vídeos) {x[1][:105]}')
