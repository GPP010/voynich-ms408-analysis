"""Seccion 23: grafica. Panel 1: fuerza del enlace segun el hueco. Paneles 2 y 3: qo- y o- ante horca en Currier B."""
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from hueco23 import *
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12});TI,SE,FO,AZ,VE,AM='#0b0b0b','#52514e','#fcfcfb','#2a78d6','#1baf7a','#eda100'
s=[q for q in espacios() if not q['dud']];rg=np.random.default_rng(23);y=np.array([q['y'] for q in s]);u=aditivo(s,y,[FO_,IZ,DE]);t=tramo(u,[q['p'] for q in s],4)
o,B,z=tres(s,np.random.default_rng(2300),400)['limpio'];an=medias(y,t)
sB=[q for q in s if q['v']=='B'];hB=sorted({q['h'] for q in sB})
def pct(Y,t,f):
    C=np.zeros((len(hB),4,2))
    for q,k in zip(Y,t):C[hB.index(q['h']),k]+=(f(q),1)
    J=rg.integers(0,len(hB),(1000,len(hB)));g=lambda S:100*S[...,0]/S[...,1];b=g(C[J].sum(1));return g(C.sum(0)),np.percentile(b,(2.5,97.5),axis=0)
tB=t[[q['v']=='B' for q in s]];qo_=lambda q:q['w'][:2]=='qo'
def sub(f):I=[i for i,q in enumerate(sB) if f(q)];return [sB[i] for i in I],tB[I]
q1=pct(*sub(lambda q:q['a']=='y'),qo_);q2=pct(*sub(lambda q:q['a'] in 'lrnm'),qo_)
Yo=[q for q in sB if q['b']=='o' and len(q['w'])>1];yo=np.array([q['y'] for q in Yo]);to=tramo(aditivo(Yo,yo,[FO_,IZ]),[q['p'] for q in Yo],4);q3=pct(Yo,to,lambda q:q['w'][1] in Gq)
print(o.round(2),an.round(2),q1[0].round(1),q2[0].round(1),q3[0].round(1))
c=lambda x,d=2:f'{x:.{d}f}'.replace('.',',').replace('-','−')
fig=plt.figure(figsize=(12.4,9.6),facecolor=FO);a=fig.add_axes([.07,.56,.9,.27]);b=fig.add_axes([.07,.1,.4,.25]);d=fig.add_axes([.57,.1,.4,.25])
for x in(a,b,d):
    x.set_facecolor(FO);[x.spines[k].set_visible(False) for k in('top','right','left')];x.spines['bottom'].set_color('#b9b8b2');x.tick_params(length=0,colors=TI);x.grid(axis='y',color='#e6e5e0',lw=1);x.set_axisbelow(True)
def p(x,i,v,lo,hi,co,m='o',tx=None,dx=.09):x.plot([i,i],[lo,hi],color=co,lw=2.6,solid_capstyle='round');x.plot(i,v,m,ms=10,color=co,mec=FO,mew=2,zorder=3);x.text(i+dx,v,tx,va='center',ha='left',fontsize=11.5,color=TI,bbox=dict(fc=FO,ec='none',pad=1.2))
X=[0,1.4,2.4,3.4,4.4,5.8,6.8];a.axhline(0,color=TI,lw=1.2);a.axhline(1,color='#b9b8b2',lw=1.2)
p(a,X[0],1.41,1.30,1.56,VE,'D','1,41')
for i in range(4):lo,hi=np.percentile(B[:,i],(2.5,97.5));p(a,X[i+1],o[i],lo,hi,AZ,'o',c(o[i]))
p(a,X[5],.28,.09,.49,VE,'D','0,28');p(a,X[6],.01,-.08,.10,VE,'D','0,01')
a.set_xlim(-.5,7.4);a.set_ylim(-.2,1.7);a.set_xticks(X);a.set_xticklabels(['Espacio\ndudoso']+[f'{n}\n{c(w,1)}' for n,w in zip(['Estrecho','Medio','Ancho','Muy ancho'],an)]+['Con un dibujo\nen medio','Al cambiar\nde renglón']);a.set_yticks([0,.5,1,1.5]);a.set_yticklabels(['0','0,5','1','1,5'])
a.text(2.9,-.62,'Espacios seguros, de menor a mayor (ancho medio en anchos de signo)',ha='center',fontsize=11,color=SE)
fig.text(.03,.965,'El enlace baja a la mitad en los huecos más anchos, y se corta al cambiar de renglón',fontsize=16.5,weight='bold',color=TI);fig.text(.03,.932,'Fuerza con que el final de una palabra elige el comienzo de la siguiente (1 = la normal, 0 = ninguna). Raya: intervalo del 95 %.',fontsize=11.5,color=SE)
fig.lines.extend([]);fig.text(.075,.882,'●',color=AZ,fontsize=13,va='center');fig.text(.095,.882,'20 folios medidos, descontados folio y letras vecinas',va='center',fontsize=11.5);fig.text(.52,.882,'◆',color=VE,fontsize=13,va='center');fig.text(.54,.882,'libro entero, sin medir el hueco (sección 22)',va='center',fontsize=11.5)
N=['Estrecho','Medio','Ancho','Muy\nancho','Al empezar\nrenglón']
fig.text(.03,.435,'qo- en B: la preferencia por ir tras -y se debilita',fontsize=13,weight='bold');fig.text(.03,.408,'% de palabras que empiezan por qo-, según lo que llevan delante',fontsize=11,color=SE)
fig.text(.53,.435,'o- ante horca en B: el hueco no la quita',fontsize=13,weight='bold');fig.text(.53,.408,'De las palabras en o-, % con k, t, p, f detrás',fontsize=11,color=SE)
for i in range(4):p(b,i-.12,q1[0][i],*q1[1][:,i],AZ,'o',c(q1[0][i],0));p(b,i+.12,q2[0][i],*q2[1][:,i],AM,'s',c(q2[0][i],0));p(d,i,q3[0][i],*q3[1][:,i],AZ,'o',c(q3[0][i],0))
b.plot(4.2,14.9,'D',ms=10,color=VE);b.text(4.32,14.9,'15',va='center',fontsize=11.5);d.plot(4.2,40.6,'D',ms=10,color=VE);d.text(4.32,40.6,'41',va='center',fontsize=11.5)
for x,m in((b,50),(d,100)):x.set_xlim(-.5,4.8);x.set_ylim(0,m);x.set_xticks([0,1,2,3,4.2]);x.set_xticklabels(N);x.set_yticks([0,m//2,m]);x.set_yticklabels(['0',f'{m//2}',f'{m} %'])
b.text(.35,45,'tras -y',color=TI,fontsize=11.5,va='center');b.plot(.2,45,'o',ms=9,color=AZ);b.plot(1.5,45,'s',ms=9,color=AM);b.text(1.65,45,'tras l, r, n, m',fontsize=11.5,va='center')
plt.savefig('../enlace_y_hueco.png',dpi=140,facecolor=FO)
