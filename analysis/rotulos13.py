"""Seccion 13: ¿que predice cada modelo para los rotulos? % de palabras de 5-8 signos que no aparecen en ningun otro sitio de un texto de igual tamano. Mas robustez del marcador. Salida: r40.txt"""
from marcador13 import *
from explora13 import informativas
R=ref();res=pickle.load(open(INT+'res13.pkl','rb'));I=informativas(R)
print('== robustez: totales por semilla no guardados por medida; puntos por huella segun la tolerancia minima (0,10 / 0,15 / 0,20), protocolo y sin submedidas no informativas')
def pun(M,f,excl):
    V=R['V']['re','espacio'];o={}
    for h,ks in list(SUB.items())+[(6,['comun','div'])]:
        z=[]
        for v in(['AB'] if h==6 else 'AB'):
            for k in ks:
                if excl and h!=6 and (v,k) not in I:continue
                c=R['cero']['re'][v][k];d=V[v][k]-c;x=M[v][k];p=(x-c)/d;tol=max(1.96*R['se'][v][k],f*abs(d))
                if x==x:z.append(1. if abs(x-V[v][k])<=tol or(k in SINTOPE and p>=1) else .5 if .5<=p<=1.5 else 0.)
        o[h]=np.mean(z)
    return ''.join(ver(o[h])[0].upper() for h in range(1,8)),sum(o.values())
for q in(('A1','lat'),('A1','ita'),('B','lat'),('B','ita'),('C','lat'),('C','ita'),('D1','-'),('D2','-'),('D3','-')):
    for c in(False,True):
        M,P,H_,d,S_=res['O'][q[0],q[1],c];t=[sum(s.values()) for s in S_];print(f"{q[0]} {q[1]}{'*' if c else ' '}",' | '.join('%s %.2f'%pun(M,f,e) for e in(0,1) for f in(.1,.15,.2)),f'| total por semilla {min(t):.2f}-{max(t):.2f}')
t,meta=load(' ~');lab=[compact(x.w.replace('~','')) for x in t if x.unit=='L' and '?' not in x.w and x.sec=='P'];tx=[l for v in 'AB' for l in voynich(v,'todo')]
tk=[w for l in tx for w in l['ws'] if ok(w)];N=len(tk)
def raras(z):
    c=Counter(z);b=[w for w in z if 5<=len(w)<=8];return 100*np.mean([c[w]==1 for w in b]),len(b)
print('\n== % de palabras (5-8 signos) que no reaparecen en el texto, tamano',N)
print('Voynich, texto corrido %.0f%% (n %d)'%raras(tk),'| seccion P %.0f%%'%(lambda c,b:100*np.mean([c[w]==1 for w in b]))(Counter(tk),[w for l in tx if l['sec'][0]=='P' for w in l['ws'] if ok(w) and 5<=len(w)<=8]))
r=random.Random(9);tt=''.join(plinio()+[w for i in '1234' for w in obra('celso'+i)]);G={'A1 Naibbe (latin)':naibbe_orig(tt,r,'B',N),'D2 autocita':autocita(N,'B',r,120,.5),'D3 rejilla':rejilla(N,'B',r,300,20),'Markov-2':markov2(N,'B',r),'D1 Timm (%d palabras)'%sum(len(l['ws']) for z in timm() for l in z):[w for z in timm() for l in z for w in l['ws']]}
from math import comb
for n,z in G.items():
    p,b=raras(z);q=p/100;print(f'{n}: {p:.0f}% (n {b}); probabilidad de ver 26 o mas de 29 = {sum(comb(29,k)*q**k*(1-q)**(29-k) for k in range(26,30)):.1e}')
b=raras([w for w in silabas(plinio()+obra("celso1234"))][:N]);print('B silabas (3+ letras, no comparables por longitud)')
for n,z in(('latin claro',plinio()+[w for i in '1234' for w in obra('celso'+i)]),('italiano claro',obra('dante'))):print(n,'palabras de 5-8 letras que no reaparecen: %.0f%%'%raras(z[:N])[0])
print('\n== rotulos de Farmaceutica de 5-8 signos: % que no aparece en el texto corrido (parrafos H,P,B,S)')
T0,_=load();S0=set(tk)
for s,n in(('c','recipientes'),('f','fragmentos de planta')):
    z=[compact(x.w) for x in T0 if x.sec=='P' and x.unit=='L' and x.sub==s and '?' not in x.w];z=[w for w in z if 5<=len(w)<=8];print(n,'n',len(z),'ausentes',sum(w not in S0 for w in z),f'{100*np.mean([w not in S0 for w in z]):.0f}%')
