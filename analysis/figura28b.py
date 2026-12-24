"""Seccion 28: figuras de la pregunta y de la curva de distancia"""
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter,FixedLocator,NullLocator
from calibra28 import *
from juicio28 import *
plt.rcParams.update({'font.family':'Helvetica','font.size':10,'text.color':'#0b0b0b','axes.labelcolor':'#52514e','xtick.color':'#52514e','ytick.color':'#0b0b0b','figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','savefig.facecolor':'#fcfcfb'})
N='#0b0b0b';G='#52514e';C={'S1':'#2a78d6','S2':'#1baf7a'};me=lambda x,_=0:f'{x:g}'.replace('.',',').replace('-','−')
def limpia(a,eje):
    for s in('top','right','left') if eje=='x' else('top','right'):a.spines[s].set_visible(False)
    for s in a.spines.values():s.set_color('#c9c8c3')
    a.tick_params(length=0);a.grid(axis=eje,color='#e8e7e3',lw=.8);a.set_axisbelow(True)
Z=pickle.load(open(INT+'voy28.pkl','rb'));MO_=[('S1','S1, sin mensaje','#2a78d6'),('S2d','S2 desordenado','#eda100'),('S2','S2, con mensaje','#1baf7a'),('celso','Celso en claro','#0f7a53'),('cocina','Recetario en claro','#0f7a53')];T={m:tab28(carga28(m),m) for m,_,_ in MO_}
def pregunta_fig(tit,sale='../pregunta_sin_parecido.png'):
    f,ax=plt.subplots(2,2,figsize=(12,7),sharey=True,sharex='row');f.subplots_adjust(left=.15,right=.98,top=.82,bottom=.08,wspace=.05,hspace=.42);g=np.random.default_rng(3)
    for k,nk in enumerate(('Orden propio','Parejas repetidas')):
        for i,v in enumerate('AB'):
            a=ax[k,i];limpia(a,'x');H=[(q,h,M['_qb'][FIL[0]][k]) for (b,h,q),M in Z.items() if b==v];x=np.mean([y for q,h,y in H if q is None]);se=0
            for h in(0,1):Y=np.array([y for q,h_,y in H if h_==h and q]);se+=(len(Y)-1)/len(Y)*((Y-Y.mean())**2).sum()/4
            se=math.sqrt(se);a.axvspan(x-1.96*se,x+1.96*se,color=N,alpha=.10,lw=0);a.axvline(x,color=N,lw=2.2)
            for j,(m,n,c) in enumerate(MO_):
                X=T[m][:,i,k];Y=len(MO_)-1-j;a.scatter(X,Y+g.uniform(-.2,.2,len(X)),s=16,color=c,alpha=.45,lw=0);a.plot([X.mean()]*2,[Y-.32,Y+.32],color=c,lw=3,solid_capstyle='round')
            a.set_yticks(range(len(MO_)-1,-1,-1));a.set_yticklabels([n for _,n,_ in MO_]);a.set_ylim(-.6,len(MO_)-.4);a.set_title(f'{nk}, Currier {v}',fontsize=11,loc='left');a.xaxis.set_major_formatter(FuncFormatter(me))
    f.text(.565,.015,'Veces lo esperado, en potencias de dos (+1 es el doble)',ha='center',color=G);h=[plt.Line2D([],[],color=N,lw=2.2),plt.Rectangle((0,0),1,1,color=N,alpha=.1,lw=0),plt.Line2D([],[],marker='o',ls='',ms=5,color=G,alpha=.5),plt.Line2D([],[],color=G,lw=3)];f.legend(h,['Voynich','su error (95 %)','un texto','media del modelo'],loc='upper left',bbox_to_anchor=(.01,.935),ncol=4,frameon=False);f.text(.015,.98,tit,fontsize=14,weight='bold',va='top');f.savefig(sale,dpi=160);plt.close(f)
def curva_fig(tit):
    V=pickle.load(open(INT+'voy28c.pkl','rb'));LA=['1–2','3–5','6–10','11–20','21–50','51–100','101–200','201–500'];X=np.arange(8);f,ax=plt.subplots(1,2,figsize=(12,4.8),sharey=True);f.subplots_adjust(left=.07,right=.98,top=.76,bottom=.14,wspace=.05);D={m:carga28o(m) for m in C};D7={m:carga27(m) for m in C}
    for a,v in zip(ax,'AB'):
        limpia(a,'y');a.set_title(f'Currier {v}',fontsize=11,loc='left');a.axhline(1,color=G,lw=1)
        for m in C:
            g=lambda Q:np.array([np.mean([Q[m,v,h,s]['_25']['_dist'][1:9] for h in(0,1)],0) for s in range(1000,1032)]);Y=g(D[m]);a.fill_between(X,*np.percentile(Y,[2.5,97.5],0),color=C[m],alpha=.18,lw=0);a.plot(X,Y.mean(0),color=C[m],lw=2);a.plot(X,g(D7[m]).mean(0),color=C[m],lw=1.4,ls=(0,(3,2)))
        a.plot(X,np.mean([V[v,h,None]['_25']['_dist'][1:9] for h in(0,1)],0),color=N,lw=2.4,marker='o',ms=6,mec='#fcfcfb');a.set_xticks(X);a.set_xticklabels(LA);a.set_xlabel('Distancia entre dos apariciones de la misma palabra (en palabras)');a.set_yscale('log');a.yaxis.set_major_locator(FixedLocator([1,2,4,8,16]));a.yaxis.set_minor_locator(NullLocator());a.yaxis.set_major_formatter(FuncFormatter(lambda t,_:'×'+me(t)))
    ax[0].set_ylabel('Veces lo esperado');f.legend([plt.Line2D([],[],color=N,lw=2.4,marker='o')]+[plt.Line2D([],[],color=C[m],lw=2) for m in C]+[plt.Line2D([],[],color=G,lw=1.4,ls=(0,(3,2)))],['Voynich','S1, sin mensaje','S2, con mensaje','los mismos en la sección 27'],loc='upper left',bbox_to_anchor=(.01,.90),ncol=4,frameon=False);f.text(.015,.975,tit,fontsize=14,weight='bold',va='top');f.savefig('../memoria_suave.png',dpi=160);plt.close(f)
if __name__=='__main__':
    pregunta_fig('Entre palabras sin parecido, el Voynich supera a S1 en parejas (sobre todo en B), no en orden propio');curva_fig('La memoria suave entra en la banda en A, pero no en B')
