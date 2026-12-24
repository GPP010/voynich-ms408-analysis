"""Figuras de la seccion 22"""
import pickle,sys
from figura20 import *
import cierre22 as C22
q95=lambda v:np.percentile(v,(2.5,97.5))
def f1():
    s=pickle.load(open(INT+'enlace22.pkl','rb'));fig,ax=plt.subplots(figsize=(10.6,5.7));fig.subplots_adjust(left=.27,right=.96,top=.78,bottom=.13);K=[('dentro','Dentro del renglón'),('dudoso','Con espacio dudoso'),('a dos palabras','A dos palabras de distancia'),('dibujo','A través de un dibujo'),('entre renglones','De un renglón al siguiente')]
    for i,(k,n) in enumerate(K):
        for g,d,c,m in(('Currier A',-.17,'#1baf7a','o'),('Currier B',.17,'#2a78d6','s')):
            o,B,N=s[False,g];a,b=q95(B[k]);ax.plot([a,b],[i+d]*2,color=c,lw=2);ax.scatter(o[k],i+d,s=85,color=c,marker=m,edgecolor='#fcfcfb',lw=1.5,zorder=3,label=g if i==0 else None);ax.text(b+.04,i+d,es(o[k]).replace('-','−'),va='center',fontsize=10)
    ax.axvline(0,color='#0b0b0b',lw=1);ax.axvline(1,color='#d5d4ce',lw=1.5,zorder=0);ax.set_yticks(range(5),[n for _,n in K]);ax.set_ylim(4.6,-.6);ax.set_xlim(-.5,2.05);ax.set_xticks([0,.5,1,1.5,2],['0\nninguno','0,5','1\ncomo dentro','1,5','2']);ax.tick_params(length=0);ax.grid(axis='x',color='#ecebe7');ax.set_axisbelow(True);fig.legend(loc='upper left',bbox_to_anchor=(.012,.87),ncol=2,frameon=False);titulo(fig,'El enlace entre palabras vecinas se corta al acabar el renglón','Fuerza con que el final de una palabra elige el comienzo de la siguiente. Raya: intervalo del 95 %.');fig.savefig('../enlace_renglones.png',dpi=150)
def f2():
    r=pickle.load(open('intermedios/comienzo22.pkl','rb'));from comienzo22 import KF;fig,ax=plt.subplots(1,2,figsize=(11.6,7),sharey=True);fig.subplots_adjust(left=.13,right=.98,top=.84,bottom=.07,wspace=.06);rB,dB,_=r['clases','B'];rA,dA,_=r['clases','A'];K=[i for i in np.argsort(-(rB[1]-rB[2])) if max(abs(rB[1][i]-rB[2][i]),abs(rA[1][i]-rA[2][i]))>=1.4]
    for a,(t,R_,d) in zip(ax,(('Currier B',rB,dB),('Currier A',rA,dA))):
        for y,i in enumerate(K):
            x=R_[1][i]-R_[2][i];l,h=np.percentile(d[:,i],(5,95));a.barh(y,x,.66,color='#eda100' if x>0 else '#2a78d6');a.plot([l,h],[y,y],color='#0b0b0b',lw=1.1);e=max(h,x) if x>0 else min(l,x);a.text(e+(.5 if x>0 else -.5),y,f'{x:+.1f}'.replace('.',',').replace('-','−'),va='center',ha='left' if x>0 else 'right',fontsize=9.5)
        a.axvline(0,color='#0b0b0b',lw=1);a.set_xlim(-28,14);a.set_xticks([-20,-10,0,10],['−20','−10','0','+10']);a.tick_params(length=0);a.grid(axis='x',color='#ecebe7');a.set_axisbelow(True);a.set_title(t,loc='left',fontsize=12,weight='bold')
    NK={'ch-,sh-':'ch-, sh-','ol-,or-':'ol-, or-','qo+galaza':'qo- + k, t, p, f','o+galaza':'o- + k, t, p, f','y+galaza':'y- + k, t, p, f','p-,f-':'p-, f-','o+otra':'o- + otra','y+otra':'y- + otra','s+otra':'s- + otra','d+otra':'d- + otra'};ax[0].set_yticks(range(len(K)),[NK.get(KF[i],KF[i].replace('+ch,sh','- + ch, sh').replace('+a','- + a').replace('+o','- + o')) for i in K]);ax[0].set_ylim(len(K)-.4,-.6);titulo(fig,'En B, qo- y o- dejan sitio a daiin, saiin, sol y a palabras con signo delante','Puntos de cambio al empezar renglón (sin los que abren párrafo) frente al interior. Raya: intervalo del 90 %.');fig.savefig('../hueco_comienzo_b.png',dpi=150)
def f3():
    O=C22.fines(C22.parrafos());rg=np.random.default_rng(5);man=lambda x:x[0][1]=='1';PP=[('interior','Interior del renglón'),('(c) ante un dibujo','Antes de un dibujo'),('(d)','Etiqueta, radio o círculo'),('(b) fin de parrafo','Fin de párrafo'),('(a) fin de renglon','Fin de renglón (no párrafo)')];fig,axs=plt.subplots(1,2,figsize=(11.4,5.4),sharey=True);fig.subplots_adjust(left=.225,right=.97,top=.72,bottom=.1,wspace=.07)
    for ax,(t,f) in zip(axs,(('Acaban en -m',C22.esm),('Acaban en -ly, -ldy',C22.esl))):
        for d,c,m,n,s in((-.17,'#1baf7a','o','mano 1 (Currier A)',True),(.17,'#2a78d6','s','demás manos (casi todo Currier B)',False)):
            U=C22.cubo_f([x for x in O if man(x)==s],f,True,lambda x:'(d)' if x[2][:3]=='(d)' else x[2])
            for y,(k,_) in enumerate(PP):
                H=[v for q,v in U.items() if q[0]==k];H=np.array(H);v=H.sum(0);B=[(lambda z:100*z[0]/max(z[1],1))(H[rg.integers(0,len(H),len(H))].sum(0)) for _ in range(600)];a,b=q95(B);x=100*v[0]/v[1];ax.plot([a,b],[y+d]*2,color=c,lw=2);ax.scatter(x,y+d,s=80,color=c,marker=m,edgecolor='#fcfcfb',lw=1.5,zorder=3,label=n if y==0 and ax is axs[0] else None);ax.text(b+.8,y+d,f'{x:.0f} %',va='center',fontsize=10)
        ax.set_yticks(range(5),[n for _,n in PP]);ax.set_ylim(4.6,-.6);ax.set_xlim(0,45);ax.set_xticks([0,10,20,30,40],['0','10','20','30','40 %']);ax.tick_params(length=0);ax.grid(axis='x',color='#ecebe7');ax.set_axisbelow(True);ax.set_title(t,loc='left',fontsize=12,weight='bold')
    fig.legend(loc='upper left',bbox_to_anchor=(.012,.86),ncol=2,frameon=False);titulo(fig,'-m no es un cierre total: baja al acabar el párrafo, salvo en la mano 1','De las palabras que podrían llevar la marca (a, o + l, r, n…), cuántas la llevan. Raya: intervalo del 95 %.');fig.savefig('../que_cierra_m.png',dpi=150)
def f4():
    VP,P_,O=pickle.load(open(INT+'tab22.pkl','rb'));X2=[(q,M) for q,s,M in pickle.load(open(INT+'exp22b0.pkl','rb'))];rows=[(('Pt','-',2),'Piezas, sección 21'),('Pt libre','+ enlace aprendido'),('Pt cons','+ comienzo sin palabra delante'),('x','+ dos números de comienzo e interior limpio*'),('P20 cons','Piezas parca, reglas nuevas'),(('Vm','-',2),'Barajado, sección 21'),('V cons','Barajado, reglas nuevas'),(('Nt','ita',1),'Naibbe, todas las tablas (sección 21)')];X=[]
    for q,_ in rows:
        if q=='x':L=[M for a,M in X2 if a==('P','dos')];h=puntos(med(L),T,R)[1];_,_,p8,p9=extra(L);X.append(list(h.values())+[p8,float(np.mean(p9))])
        else:X.append(list(O[q][0].values())+[O[q][1],O[q][2]])
    X=np.array(X);cm=LinearSegmentedColormap.from_list('a',['#f1f0ec','#b7d3f2','#2a78d6']);fig,ax=plt.subplots(figsize=(12,6.4));fig.subplots_adjust(left=.33,right=.985,top=.75,bottom=.075);yy=[0,1,2,3,4.35,5.7,6.7,8.05];xx=[0,1,2,3,4,5,6,7.3,8.3]
    for i,y in enumerate(yy):
        for j,x in enumerate(xx):v=X[i,j];ax.add_patch(plt.Rectangle((x-.48,y-.46),.96,.92,color=cm(v)));ax.text(x,y,es(v),ha='center',va='center',color='white' if v>.82 else '#0b0b0b',fontsize=10.5)
        ax.text(9.55,y,es(X[i].sum()),ha='center',va='center',weight='bold',fontsize=12)
    ax.set_xlim(-.55,10.1);ax.set_ylim(8.6,-.55);ax.set_yticks(yy,[n for _,n in rows]);ax.set_xticks([]);ax.tick_params(length=0)
    for x,t in zip(xx+[9.55],['1\nentropía','2\nespacios','3\ncomienzo','4\npares\nprohib.','5\ncierre','6\nA y B','7\nsección','8\nplano','9\nbloques','Total\nde 9']):ax.text(x,-.62,t,ha='center',va='bottom',fontsize=10,color=G)
    fig.text(.018,.025,'* Exploratorio: regla añadida después de ver los resultados sellados.',fontsize=9.5,color=G);titulo(fig,'La huella 3 sigue abierta con las reglas nuevas','0 = falla, 1 = cumple. Media de 8 textos por modelo.');fig.savefig('../duelo_enlace.png',dpi=150);print(X.sum(1).round(2))
if __name__=='__main__':[globals()[f]() for f in sys.argv[1:]]
