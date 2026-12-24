"""Figuras de la seccion 21"""
import pickle,sys
from figura20 import *
import sust21 as S21,marcas21 as M21,corre21b as D21,corre21c as W21
def f1():
    T=S21.tabla20();rg=np.random.default_rng(5);R=[]
    for n,zs in(('Mano 2 (B)',S21.GRU['mano 2']),('Mano 3 (casi todo B)',S21.GRU['mano 3']),('O–S (mano 1, A)',('O-S',)),('A–G (mano 1, A)',('A-G',))):R.append((n,)+S21.balance(T,S21.margen,zs,rg)[:2])
    DB=('Bot2','Baln','Q2');DA=('O-S','A-G')
    for n,zs in(('Currier B',DB),('Currier A',DA)):R.append((n,)+S21.balance(T,S21.dibujo,zs,rg)[:2])
    iy,io=S21.IK['y+galaza'],S21.IK['o+galaza'];fig,ax=plt.subplots(figsize=(10.6,6));fig.subplots_adjust(left=.22,right=.97,top=.76,bottom=.12);yy=[.4,1.4,2.4,3.4,5.4,6.4]
    for (n,o,B),y in zip(R,yy):
        for j,c,d,l in((iy,'#eda100',-.18,'y- ante k, t, p, f (ykeedy, ytaiin)'),(io,'#2a78d6',.18,'o- ante k, t, p, f (okeedy, otaiin)')):a,b=np.percentile(B[:,j],(5,95));ax.barh(y+d,o[j],.34,color=c,edgecolor='#fcfcfb',lw=1.5,label=l if y==.4 else None);ax.plot([a,b],[y+d]*2,color='#0b0b0b',lw=1.3);e=max(b,o[j]) if o[j]>0 else min(a,o[j]);ax.text(e+(.4 if o[j]>0 else -.4),y+d,f'{o[j]:+.1f}'.replace('.',',').replace('-','−'),va='center',ha='left' if o[j]>0 else 'right',fontsize=10)
        print(n,o.round(1))
    for y,t in((-.25,'Al empezar renglón'),(4.75,'Tras un dibujo')):ax.text(-.012,y,t,transform=ax.get_yaxis_transform(),ha='right',va='center',weight='bold')
    ax.axvline(0,color='#0b0b0b',lw=1);ax.set_yticks(yy,[r[0] for r in R]);ax.set_ylim(6.9,-.6);ax.set_xlim(-17,21);ax.set_xticks([-15,-10,-5,0,5,10,15,20],['−15','−10','−5','0','5','10','15','20']);ax.tick_params(length=0);ax.grid(axis='x',color='#ecebe7');ax.set_axisbelow(True);ax.set_xlabel('Puntos de cambio frente al interior del renglón (% de las palabras)');fig.legend(loc='upper left',bbox_to_anchor=(.012,.895),ncol=2,frameon=False);titulo(fig,'La y- gana siempre, pero la o- no siempre pierde');fig.text(.97,.02,'Raya negra: intervalo del 90 %',ha='right',fontsize=9.5,color=G);fig.savefig('../y_por_o.png',dpi=150)
def f2():
    r=pickle.load(open(INT+'virgen21.pkl','rb'));fil=[('margen conocido','Margen (sección 20)'),('parrafo','Párrafos nuevos'),('dibujo conocido','Dibujo (sección 20)'),('etiqueta','Etiquetas'),('radio','Radios'),('circulo','Círculos')];yy=[0,1,2.5,3.5,4.5,5.5];fig,axs=plt.subplots(2,2,figsize=(11.2,7.6),sharex=True,sharey=True);fig.subplots_adjust(left=.175,right=.98,top=.83,bottom=.085,hspace=.3,wspace=.06)
    for ax,(q,t) in zip(axs.T.flat,{('ini','a'):'Inicio: d-, s-, y- ante k, t, p, f',('fin','a'):'Final: -ly, -ldy',('ini','b'):'Inicio: y-, t- ante ch-, sh-',('fin','b'):'Final: -m'}.items()):
        for (k,n),y in zip(fil,yy):
            o,ic=r[k];x=math.exp(o[q]);a,b=np.exp(ic[q]);pg=k in('margen conocido','parrafo');c,m=('#eda100','D') if pg else ('#4a3aa7','s');nu='conocido' not in k;ax.plot([a,b],[y,y],color=c,lw=2);ax.scatter(x,y,s=85,color=c if nu else '#fcfcfb',edgecolor=c,marker=m,lw=2,zorder=3);ax.text(max(b,x)*1.12,y,'×'+es(x,1),va='center',fontsize=10)
        ax.axvline(1,color='#0b0b0b',lw=1);ax.set_xscale('log');ax.set_xlim(.1,60);ax.set_xticks([.1,.3,1,3,10,30],['0,1','0,3','1','3','10','30']);ax.minorticks_off();ax.set_yticks(yy,[n for _,n in fil]);ax.set_ylim(6.05,-.55);ax.tick_params(length=0);ax.grid(axis='x',color='#ecebe7');ax.set_axisbelow(True);ax.set_title(t,loc='left',fontsize=11.5,weight='bold')
    for ax in axs[1]:ax.set_xlabel('Veces lo esperado por el interior (escala logarítmica)')
    from matplotlib.lines import Line2D as L;fig.legend([L([],[],marker=m,color=c,mfc=f,ms=8,mew=2,lw=0) for m,c,f in(('D','#eda100','#eda100'),('s','#4a3aa7','#4a3aa7'),('D','#52514e','#fcfcfb'))],['borde de página','tramo suelto o junto a un dibujo','hueco: ya medido en la sección 20'],loc='upper left',bbox_to_anchor=(.012,.925),ncol=3,frameon=False);titulo(fig,'y-, t- ante ch-, sh- es solo de página; -m también cierra etiquetas');fig.savefig('../zonas_virgenes.png',dpi=150)
def f3():
    Z=pickle.load(open(INT+'pal21.pkl','rb'));rg=np.random.default_rng(9);F,B=W21.bits(Z,True);m=-B.mean(0);h,_,t=W21.aciertos(Z,rg,4);print(m.round(2),h[:,2],t);O=['Pt','P20','P0','V1','Nt','N20','N0','Vm'];N=dict(Pt='Piezas, todos los pares',P20='Piezas, 20 pesos por bloque',P0='Piezas, sin pesos',V1='Barajado, un signo cambiado',Nt='Naibbe, todas las tablas',N20='Naibbe, 20 cambios',N0='Naibbe publicada',Vm='Barajado + reglas');C=lambda q:'#2a78d6' if q[0]=='P' else '#eda100' if q[0]=='N' else '#1baf7a';fig,ax=plt.subplots(1,2,figsize=(11.4,5.6),sharey=True);fig.subplots_adjust(left=.235,right=.97,top=.77,bottom=.07,wspace=.1)
    for a,v,ti,f in((ax[0],m,'Bits por palabra nueva (menos es mejor)',lambda x:es(x,1)),(ax[1],h[:,2],'Palabras nuevas acertadas en 6 listas de 1000',lambda x:f'{x:.0f}')):
        for i,q in enumerate(O):x=v[W21.MOD.index(q)];a.barh(i,x,.62,color=C(q));a.text(x+max(v)*.015,i,f(x),va='center',fontsize=11)
        a.set_xlim(0,max(v)*1.12);a.set_xticks([]);a.set_yticks(range(8),[N[q] for q in O]);a.set_ylim(7.6,-.6);a.tick_params(length=0);a.set_title(ti,loc='left',fontsize=11.5,weight='bold')
    titulo(fig,'Las piezas anticipan mejor las palabras que nunca han visto',f'{len(F)} apariciones nuevas ({t} formas) en hojas no vistas. Signos sueltos al azar: {es(m[-1],1)} bits.');fig.savefig('../palabras_nuevas.png',dpi=150)
def f4():
    Z=D21.junta21();rows=[('Pt','-',0),('Pt','-',1),('Pt','-',2),('P20','-',0),('P20','-',1),('Nt','ita',0),('Nt','ita',1),('N20','ita',0),('N20','ita',1),('Vm','-',0),('Vm','-',1),('Vm','-',2)];RN=['regla de la sección 20','ampliada','ampliada doble'];MN=dict(Pt='Piezas, todos los pares',P20='Piezas, 20 pesos',Nt='Naibbe, todas las tablas',N20='Naibbe, 20 cambios',Vm='Barajado + reglas');X=[]
    for q in rows:h=puntos(med(Z[q]),T,R)[1];_,_,p8,p9=extra(Z[q]);X.append(list(h.values())+[p8,float(np.mean(p9))])
    X=np.array(X);cm=LinearSegmentedColormap.from_list('a',['#f1f0ec','#b7d3f2','#2a78d6']);fig,ax=plt.subplots(figsize=(11.8,7.4));fig.subplots_adjust(left=.33,right=.985,top=.775,bottom=.03);yy=[0,1,2,3.35,4.35,5.7,6.7,8.05,9.05,10.4,11.4,12.4];xx=[0,1,2,3,4,5,6,7.3,8.3]
    for i,y in enumerate(yy):
        for j,x in enumerate(xx):v=X[i,j];ax.add_patch(plt.Rectangle((x-.48,y-.46),.96,.92,color=cm(v)));ax.text(x,y,es(v),ha='center',va='center',color='white' if v>.82 else '#0b0b0b',fontsize=10.5)
        ax.text(9.55,y,es(X[i].sum()),ha='center',va='center',weight='bold',fontsize=12)
    ax.set_xlim(-.55,10.1);ax.set_ylim(12.95,-.55);ax.set_yticks(yy,[f'{MN[q[0]]}: {RN[q[2]]}' if q[2]==0 else RN[q[2]] for q in rows]);ax.set_xticks([]);ax.tick_params(length=0)
    for x,t in zip(xx+[9.55],['1\nentropía','2\nespacios','3\ncomienzo','4\npares\nprohib.','5\ncierre','6\nA y B','7\nsección','8\nplano','9\nbloques','Total\nde 9']):ax.text(x,-.62,t,ha='center',va='bottom',fontsize=10,color=G)
    titulo(fig,TIT21,'0 = falla, 1 = cumple. Media de 8 textos por modelo. Naibbe con texto de recetario en italiano.');fig.savefig('../duelo_regla_ampliada.png',dpi=150)
TIT21='La regla ampliada sube poco: Piezas de 7,97 a 8,31; barajado de 7,64 a 7,97'
if __name__=='__main__':[globals()[f]() for f in sys.argv[1:]]
