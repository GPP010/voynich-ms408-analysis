"""Seccion 30, Fase 1: recuentos por pagina en Balnearia y Zodiaco. No usa imagenes."""
import re,sys
from collections import Counter,defaultdict
from voy import clean
from textos import compact
ZOD='f70v2 f70v1 f71r f71v f72r1 f72r2 f72r3 f72v3 f72v2 f72v1 f73r f73v'.split()
MES=dict(zip(ZOD,['Piscis, marzo','Aries, abril (oscuro)','Aries, abril (claro)','Tauro, mayo (claro)','Tauro, mayo (oscuro)','Géminis, junio','Cáncer, julio','Leo, agosto','Virgo, septiembre','Libra, octubre','Escorpio, noviembre','Sagitario, diciembre']))
def lee():
    """renglones (pagina, tipo, texto, abre parrafo, comentario anterior)"""
    o=[];c=''
    for l in open('../datos/ZL3b-n.txt',encoding='latin-1'):
        if l[0]=='#':c=l.strip('# \n') or c;continue
        m=re.match(r'^<(f\w+)\.(\w+),(.)(\w)(\w)[^>]*>\s+(.*)$',l)
        if m:o.append(dict(p=m[1],n=m[2],e=m[3],t=m[4]+m[5],x=m[6],c=c));c=''
    return o
def pal(x):return [w for w in (compact(w) for w in clean(x)) if w]
def bal(p):m=re.match(r'f(\d+)[rv]$',p);return bool(m) and 75<=int(m[1])<=84
if __name__=='__main__':
    L=lee();print('ZODIACO: anillo de texto Cc y grupos de rotulos (separados por comentario)');T=Counter()
    for p in ZOD:
        g=[];cc=[]
        for l in L:
            if l['p']!=p:continue
            if l['t'][0]=='C':cc.append(len(pal(l['x'])))
            elif l['t'][0]=='L':
                if l['e']=='@' or not g:g.append([l['c'][:34],0,0])
                g[-1][1]+=1;g[-1][2]+=len(pal(l['x']))
            else:print('otro',p,l['t'],l['x'][:40])
        print(p,MES[p],'| anillos de texto',cc,'| rotulos',g);T['cc']+=len(cc);T['pcc']+=sum(cc);T['rot']+=sum(x[1] for x in g);T['prot']+=sum(x[2] for x in g)
    print(dict(T));print('BALNEARIA');T=Counter()
    for p in dict.fromkeys(l['p'] for l in L if bal(l['p'])):
        q=[l for l in L if l['p']==p];P=[l for l in q if l['t'][0]=='P'];c=Counter(parr=sum('<%>' in l['x'] for l in P),rengl=len(P),pal=sum(len(pal(l['x'])) for l in P),cortes=sum(l['x'].count('<->') for l in P),dud=sum(l['x'].count(',') for l in P),rot=sum(l['t'][0]=='L' and l['t']!='L0' for l in q),prot=sum(len(pal(l['x'])) for l in q if l['t'][0]=='L' and l['t']!='L0'));print(p,dict(c),dict(Counter(l['t'] for l in q)));T+=c
    print(dict(T))
