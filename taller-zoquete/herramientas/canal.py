import sys;sys.argv=['x']
exec(open('/home/user/taller-tmp/comp.py').read().split("C=sys.argv")[0])
from concurrent.futures import ThreadPoolExecutor as T
B='https://www.youtube.com/@ZoqueteYT'
with T(5) as e:D=dict(zip(['','/about','/shorts','/videos','/playlists'],e.map(lambda p:get(B+p),['','/about','/shorts','/videos','/playlists'])))
m=next(walk(D[''] or {},'channelMetadataRenderer'),{});print({k:m.get(k) for k in('title','description','keywords','vanityChannelUrl','isFamilySafe')})
i=next(walk(D['/about'] or {},'aboutChannelViewModel'),{});print({k:i.get(k) for k in('subscriberCountText','viewCountText','videoCountText','country','links','description')},(i.get('joinedDateText')or{}).get('content'))
print('banner',bool(list(walk(D[''] or {},'imageBannerViewModel'))),'avatar',(m.get('avatar')or{}).get('thumbnails'))
print('pestañas',[t.get('title') for t in walk(D[''] or {},'tabRenderer')])
print('secciones inicio',[next(iter(x)) for x in walk(D[''] or {},'contents') if isinstance(x,dict)][:3],[ (s.get('title')or{}).get('runs',[{}])[0].get('text') for s in walk(D[''] or {},'shelfRenderer')],[(s.get('title')or{}).get('runs',[{}])[0].get('text') for s in walk(D[''] or {},'reelShelfRenderer')])
for x in walk(D['/shorts'] or {},'shortsLockupViewModel'):print('SHORT',x.get('accessibilityText'),x.get('entityId','')[-11:])
for v in walk(D['/videos'] or {},'videoRenderer'):print('VIDEO',v.get('videoId'),v.get('title',{}).get('runs'),v.get('viewCountText'))
print('listas',[x.get('metadata',{}).get('lockupMetadataViewModel',{}).get('title',{}).get('content') for x in walk(D['/playlists'] or {},'lockupViewModel')])
# imagenes
av=(m.get('avatar')or{}).get('thumbnails');
if av:subprocess.run(['curl','-sS','-m','20','-o','av.jpg',av[-1]['url']])
b=next(walk(D[''] or {},'imageBannerViewModel'),None)
if b:
    s=b['image']['sources'][-1]['url'];subprocess.run(['curl','-sS','-m','20','-o','ban.jpg',s])
