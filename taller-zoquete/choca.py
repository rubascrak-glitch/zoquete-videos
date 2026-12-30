# avisa de los nombres repetidos entre el catalogo comun y las escenas nuevas: python3 choca.py eNN.py
import re,sys
sys.path.insert(0,'/home/user/taller-tmp')
from base10 import CAB
def nom(s):
    r=set()
    for l in s.split('\n'):
        if not re.match(r'(const|let|function) ',l):continue
        r|=set(re.findall(r'(?:^(?:const|let) |[,;](?:const )?)([A-Za-z_]\w*)=(?!=)',l))|set(re.findall(r'^function (\w+)',l))
    return r
s=open(sys.argv[1]).read();js=s[s.index("r'''")+4:s.index("\n''')")]
top={m for l in js.split('\n') for m in re.findall(r'^const (\w+)=',l)}|{m for l in js.split('\n') if l.startswith('const ') and '=>' not in l for m in re.findall(r',([A-Za-z_]\w*)=',l)}
print('CHOCAN:',sorted(x for x in top if re.search(r'(?:const |let |,|function )'+x+r'\b(?:=|\()',CAB)))
