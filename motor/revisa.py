"""Parte la narración en trozos de 15 s con los tiempos reales de la voz y marca lo mecánico.
Uso: python3 motor/revisa.py linea.json   (el juicio de "¿aporta algo nuevo?" lo pone quien revisa)"""
import json,sys,re
P=json.load(open(sys.argv[1]))['planos'];F=[(p['t0']+a,p['t0']+a+d,p['id'],f) for p in P for (a,d),f in zip(p['lin'],p['frases'])]
FIN=r'en resumen|para terminar|para acabar|eso es todo|gracias por ver|en conclusi[oó]n|hasta aqu[ií]'
HUECO=r'sin lugar a dudas|es importante destacar|en el mundo de|a lo largo de la historia|fascinante|prep[aá]rate para|no te lo vas a creer|increíble'
YO=r'\b(yo|mi|mis|me|conmigo)\b';tot=P[-1]['t0']+P[-1]['dur'];pal=sum(len(f[3].split()) for f in F)
print(f'Duración {tot/60:.1f} min · {pal} palabras · {pal/tot*60:.0f} por minuto' + ('  << MENOS DE 8 MIN' if tot<480 else ''))
print('\n1ª frase:',F[0][3],'\n2ª frase:',F[1][3],'\nÚltima:  ',F[-1][3],'' if F[-1][3].strip().endswith('?') else '  << NO ACABA EN PREGUNTA')
t=0
while t<tot:
    g=[f for f in F if t<=f[0]<t+15];x=' '.join(f[3] for f in g);m=[]
    if not re.search(r'\d|\?|\b(mil|cien|cero|siglos?|metros|kil[oó]metros|grados|meses|pero|solo que|hasta que|salvo|aunque|entonces|tampoco|no)\b',x,re.I):m.append('SIN DATO, GIRO NI PREGUNTA')
    if re.search(FIN,x,re.I):m.append('ANUNCIA EL FINAL')
    if re.search(HUECO,x,re.I):m.append('FRASE DE TODOS')
    print(f'\n[{int(t//60)}:{int(t%60):02d}]',' '.join('<< '+k for k in m),'\n  ',x);t+=15
print('\nAlgo propio por minuto (yo/mi/me):')
for k in range(int(tot//60)+1):
    g=[f[3] for f in F if k*60<=f[0]<k*60+60 and re.search(YO,f[3],re.I)];print(f'  min {k}:',len(g),'' if g else '<< NADA PROPIO','|',(g or [''])[0][:80])
