import re,textwrap
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter,FixedLocator,NullLocator
plt.rcParams.update({'font.family':'Helvetica','font.size':10,'text.color':'#0b0b0b','axes.labelcolor':'#52514e','xtick.color':'#52514e','ytick.color':'#0b0b0b','figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','savefig.facecolor':'#fcfcfb'})
N='#0b0b0b';G='#52514e';AZ,VE,NA,MO='#2a78d6','#1baf7a','#eda100','#4a3aa7'
def limpia(a):
    for s in('top','right','left'):a.spines[s].set_visible(False)
    a.spines['bottom'].set_color('#c9c8c3');a.tick_params(length=0);a.grid(axis='x',color='#e8e7e3',lw=.8);a.set_axisbelow(True)
def titulo(f,t,s,y=.975):f.text(.02,y,t,fontsize=14,weight='bold',va='top');f.text(.02,y-.065,s,fontsize=10,color=G,va='top')
# 1 plantas
r=open('r132.txt').read();P=[int(x) for x in re.findall(r"-f10\dv?r?\d': '(\d+) de 85'",r)];assert len(P)==7
f,a=plt.subplots(figsize=(10,4.3));f.subplots_adjust(left=.27,right=.96,top=.76,bottom=.17);limpia(a)
a.axvline(43,color=G,lw=1,ls=(0,(4,3)));a.text(44,2.5,'lo esperado al azar',ha='left',fontsize=9,color=G)
for y,x,k in((2,P,'l'),(1,[9,2,5],'l'),(0,[77,76,9,63,67],'l')):a.scatter(x,[y]*len(x),s=95,color=N,ec='#fcfcfb',lw=1.5,zorder=3)
a.scatter([28],[1],s=80,fc='#fcfcfb',ec=N,lw=1.6,zorder=3);a.annotate('f23r, con la planta\nque da ZL3b',(28,1),(30,1),fontsize=9,color=G,va='center')
a.set_yticks([2,1,0]);a.set_yticklabels(['Texto de la página\n7 parejas firmes','Rótulo de la planta\n3 parejas firmes','Rótulo de la planta\n5 parejas dudosas']);a.set_ylim(-.5,2.75);a.set_xlim(0,87);a.set_xticks([1,20,43,60,85]);a.set_xlabel('Puesto de la página de Botánica publicada entre las 85 de su bloque y mano (1 = la que más se parece)')
titulo(f,'Las páginas emparejadas no comparten vocabulario; los rótulos, con dudas','Si el texto hablara de la planta, los puntos se juntarían a la izquierda.');f.savefig('../plantas_repetidas.png',dpi=160);plt.close(f)
# 2 orden
r=open('r133.txt').read();f,ax=plt.subplots(1,3,figsize=(12,4.6),sharey=True);f.subplots_adjust(left=.19,right=.98,top=.72,bottom=.14,wspace=.08)
M=[('Piezas con habitos de pagina','Piezas con costumbres\nde página (sin mensaje)',AZ),('Celso en bloques (Naibbe enc.)','Celso en bloques',NA),('Celso en bloques, baraja por pagina','Celso en bloques,\ntablas por página',NA),('Timm, texto publicado (sin mensaje)','Timm (sin mensaje)',MO),('Celso','Celso',VE),('Recetario s. XIV','Recetario del s. XIV',VE)]
for a,(v,t) in zip(ax,(('A','A (ya visto)'),('B','B (ya visto)'),('U','B no usado (confirmación)'))):
    limpia(a);z=re.search(rf'== {v} .*?orden propio (-?[\d.]+) ± ([\d.]+).*?\n(.*?)\n',r,re.S);o,e=float(z[1]),float(z[2]);a.axvspan(o-1.96*e,o+1.96*e,color=N,alpha=.10,lw=0);a.axvline(o,color=N,lw=2);a.axvline(0,color='#c9c8c3',lw=1)
    for i,(k,n,c) in enumerate(M):
        m,l,h=map(float,re.search(re.escape(f"'{k}': '")+r"(-?[\d.]+) \((-?[\d.]+) a (-?[\d.]+)\)",z[3]).groups());y=5-i;a.plot([l,h],[y,y],color=c,lw=3,solid_capstyle='round');a.scatter([m],[y],s=75,color=('#fcfcfb' if 'baraja' in k else c),ec=(c if 'baraja' in k else '#fcfcfb'),lw=1.8,zorder=3)
    a.set_title(t,fontsize=11,loc='left',pad=20);a.text(o,5.62,'Voynich '+f'{o:.2f}'.replace('.',',').replace('-','−'),fontsize=9.5,ha='center',weight='bold');a.set_ylim(-.5,5.55);a.set_xlim(-1.35,4);a.xaxis.set_major_formatter(FuncFormatter(lambda x,_:f'{x:g}'.replace('-','−')))
ax[0].set_yticks(range(5,-1,-1));ax[0].set_yticklabels([n for _,n,_ in M]);ax[1].set_xlabel('Orden propio de las parejas repetidas (0 = igual en su orden que al revés; +1 = el doble en su orden)')
titulo(f,'Sin las palabras partidas, las parejas del Voynich no tienen orden propio','Punto y barra: mediana y 95 % de 16 textos. Línea y franja negras: Voynich y su margen del 95 %.');f.savefig('../orden_parejas.png',dpi=160);plt.close(f)
# 3 pico
r=open('r134.txt').read();S={v:r.split(f'== {v}\n')[1].split('\n== ')[0] for v in 'AB'};f,ax=plt.subplots(1,2,figsize=(12,5),sharey=True);f.subplots_adjust(left=.19,right=.98,top=.74,bottom=.14,wspace=.06)
C=[('todas','seguidas','Iguales, seguidas'),('todas','una en medio','Iguales, con una en medio'),('raras 2-3','1-2','Raras (2–3 veces)'),('frecuentes','1-2','Muy frecuentes'),('parecidas','1-2','A un signo de distancia')]
for a,v,t in zip(ax,'AB',('A','B')):
    limpia(a);a.set_title(t,fontsize=11,loc='left')
    for i,(k,d,n) in enumerate(C):
        for dy,zz,rell in((.13,'mismo renglon',1),(-.17,'cruza el salto',0)):
            q=re.search(rf'  {k} +{d}, {zz} +(-?[\d.]+) ± ([\d.]+).*?hasta (-?[\d.]+)\)',S[v]);x,e,h=map(float,q.groups());y=4-i+dy;n0=float(re.search(rf'  {k} +{d}, {zz} .*?n \[([\d.]+)',S[v])[1])
            a.plot([2**h]*2,[y-.13,y+.13],color=AZ,lw=2.5)
            if n0==0:a.scatter([.4],[y],marker='x',s=40,color=G,lw=1.5);continue
            a.plot([2**(x-1.96*e),2**(x+1.96*e)],[y,y],color=N,lw=1.6);a.scatter([2**x],[y],s=70,color=N if rell else '#fcfcfb',ec='#fcfcfb' if rell else N,lw=1.6,zorder=3)
    a.set_xscale('log');a.set_xlim(.33,24);a.axvline(1,color=G,lw=1);a.xaxis.set_major_locator(FixedLocator([.5,1,2,4,8,16]));a.xaxis.set_minor_locator(NullLocator());a.xaxis.set_major_formatter(FuncFormatter(lambda x,_:'×'+f'{x:g}'.replace('.',',')))
ax[0].set_yticks(range(4,-1,-1));ax[0].set_yticklabels([n for *_,n in C]);f.text(.585,.03,'Veces lo esperado, a 1–2 palabras',ha='center',color=G)
h=[plt.Line2D([],[],marker='o',ls='',ms=8,color=N),plt.Line2D([],[],marker='o',ls='',ms=8,mfc='#fcfcfb',mec=N,mew=1.6),plt.Line2D([],[],marker='x',ls='',ms=6,color=G),plt.Line2D([],[],color=AZ,lw=2.5)]
f.legend(h,['mismo renglón','cruzando el salto','ningún caso','tope del texto sin mensaje con costumbres de página'],loc='upper left',bbox_to_anchor=(.01,.875),ncol=4,frameon=False,fontsize=9.5)
f.text(.02,.975,'El pico está dentro del renglón y no al saltar al siguiente',fontsize=14,weight='bold',va='top');f.text(.02,.91,'Barras: margen del 95 %. A la derecha de la marca azul, más que las costumbres de página.',color=G,va='top');f.savefig('../pico_desglose.png',dpi=160);plt.close(f)
