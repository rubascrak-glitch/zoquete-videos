import re,json
s=open('PUBLICAR.md').read()
F=json.load(open('/tmp/claude-0/s/748933060679/scratchpad/orden.json'))
B={}
for e,f in F:
    m=re.search(r'## \d+\. ([^\n]+?) · [^\n]+\nArchivo: `[^`]+`\n\n(.*?)(?=\n## |\Z)',s[s.index('Archivo: `'+f)-200 if s.index('Archivo: `'+f)>200 else 0:],re.S)
    i=s.index('Archivo: `'+f);h=s.rfind('\n## ',0,i);t=s[h+1:s.find('\n## ',i) if s.find('\n## ',i)>0 else None]
    n=re.match(r'## \d+\. (.+) · ',t)[1];c=re.findall(r'```\n(.*?)\n```',t,re.S);assert len(c)==3,(e,len(c))
    B[e]=dict(n=n,titulo=c[0],desc=c[1].replace('👉 Suscríbete a Zoquete y dale a like: siempre se ríe, casi siempre se equivoca.','👉 Suscríbete a Zoquete y dale a like: siempre se ríe, casi siempre se equivoca.'),com=c[2])
O=['10-ladrillo','08-hielo','11-quejas','12-duelo','03-vasija','09-pueblo','05-rizo','04-aceite','07-carretas','06-rosa']
D=['jueves 24','viernes 25','sábado 26','domingo 27','lunes 28'];P=[]
o='# Zoquete: 10 vídeos en 5 días\n\n| Día (diciembre) | 14:00 | 20:00 |\n|---|---|---|\n'+''.join(f"| {D[k]} | {B[O[2*k]]['n']} | {B[O[2*k+1]]['n']} |\n" for k in range(5))
for i,e in enumerate(O):
    b=B[e];h='14' if i%2==0 else '20';assert len(b['titulo'])<=100 and '<' not in b['desc']
    P.append(dict(e=e,**b,cat='23' if e in('10-ladrillo','11-quejas','09-pueblo') else '27',at=f'2026-12-{24+i//2}T{h}:00:00+01:00'))
    o+=f"\n## {i+1}. {b['n']} · {D[i//2]}, {h}:00\nArchivo: `zoquete-{e}-v4.mp4`\n\n**Título**\n```\n{b['titulo']}\n```\n**Descripción**\n```\n{b['desc']}\n```\n**Comentario para fijar**\n```\n{b['com']}\n```\n"
json.dump(P,open('/tmp/claude-0/s/748933060679/scratchpad/plan.json','w'),ensure_ascii=False,indent=1);open('PUBLICAR.md','w').write(o)
for p in P:print(p['at'],p['e'],p['cat'],p['titulo'],'\n',p['desc'],'\n')
