"""Graficas de la seccion 25: mapa de dos ejes y distancia entre repeticiones."""
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from juicio25 import *
from largo25 import TR
C=carga();Z,res,B=pickle.load(open(INT+'voy25.pkl','rb'))
INK,SEC2,BG='#0b0b0b','#52514e','#fcfcfb';V_,A_,Y_,M_='#1baf7a','#2a78d6','#eda100','#4a3aa7'
plt.rcParams.update({'font.size':11,'axes.edgecolor':'#b9b8b4','axes.labelcolor':SEC2,'xtick.color':INK,'ytick.color':INK,'figure.facecolor':BG,'axes.facecolor':BG,'savefig.facecolor':BG})
es=lambda x,p=None:f'{x:g}'.replace('.',',').replace('-','−')
GR=[(('celso','cocina'),V_,'o','Con mensaje, en claro (Celso, recetario)'),(('nbc','nbk','nboc'),Y_,'s','Con mensaje, en bloques cortos'),(('nbpc',),'none','s','Bloques cortos, tablas distintas por página'),(('piezas',),A_,'^','Piezas 8,80, sin mensaje'),(('pag',),'nonea','^','Piezas con costumbres de página, sin mensaje'),(('timm',),M_,'v','Autocopia publicada por Timm, sin mensaje')]
def mapa():
    f,ax=plt.subplots(1,2,figsize=(12.4,6.6),sharey=True);X,Y=NOM[0],NOM[3]
    for a,v in zip(ax,'AB'):
        a.axhline(0,color='#dddcd8',lw=1,zorder=0);a.axvline(0,color='#dddcd8',lw=1,zorder=0)
        for ms,c,mk,n in GR:
            P=[M for (m,w,s),M in C.items() if m in ms and w==v];a.scatter([p[X] for p in P],[p[Y] for p in P],s=38,marker=mk,facecolor=c if c[:4]!='none' else 'none',edgecolor={'none':'#b97f00','nonea':A_}.get(c,BG),linewidth=.8 if c[:4]!='none' else 1.4,label=n,zorder=2)
        M,se,r=res[v];a.errorbar(M[X],M[Y],xerr=1.96*se[X],yerr=1.96*se[Y],color=INK,lw=2,zorder=4);a.scatter([M[X]],[M[Y]],s=170,marker='D',color=INK,edgecolor=BG,linewidth=2,zorder=5,label='Voynich (raya: 95 %)');a.set_title(f'Currier {v}',loc='left',fontweight='bold',fontsize=12.5)
        a.set_xlabel('Agrupación: las palabras se repiten dentro de su página →');a.xaxis.set_major_formatter(es);a.yaxis.set_major_formatter(es)
        for s in('top','right'):a.spines[s].set_visible(False)
    ax[0].set_ylabel('Orden: se repiten parejas fijas de palabras →');h,l=ax[0].get_legend_handles_labels();f.legend(h,l,loc='lower center',ncol=3,frameon=False,fontsize=10.5,bbox_to_anchor=(.5,0));return f,ax
def dist():
    f,ax=plt.subplots(1,2,figsize=(12.4,5.6),sharey=True);x=[(a*b)**.5 for a,b in zip(TR,TR[1:])]
    for a,v in zip(ax,'AB'):
        y=lambda d:np.log2(np.maximum(np.array(d[1:len(TR)]),.05));fin=[]
        for ms,c,n in((('celso',),V_,'Celso'),(('cocina',),V_,'Recetario'),(('nbc',),Y_,'Celso en bloques'),(('piezas',),A_,'Piezas'),(('pag',),A_,'Piezas, costumbres de página'),(('timm',),M_,'Autocopia (Timm)')):
            q=np.mean([y(M['_dist']) for (m,w,s),M in C.items() if m in ms and w==v],0);a.plot(x,q,color=c,lw=2,ls='--' if n in('Recetario','Piezas, costumbres de página') else '-',label=n)
        a.plot(x,y(res[v][0]['_dist']),color=INK,lw=3,marker='D',ms=6,label='Voynich');a.axhline(0,color='#b9b8b4',lw=1,zorder=0);a.set_xscale('log');a.set_xticks([2,10,100,1000]);a.xaxis.set_major_formatter(es);a.minorticks_off();a.yaxis.set_major_formatter(lambda t,p:'×'+es(round(2.**t,2)));a.set_yticks(range(-2,5));a.set_title(f'Currier {v}',loc='left',fontweight='bold',fontsize=12.5);a.set_xlabel('Palabras entre dos apariciones de la misma palabra')
        for s in('top','right'):a.spines[s].set_visible(False)
    ax[0].set_ylabel('Veces lo esperado al azar');h,l=ax[0].get_legend_handles_labels();f.legend(h,l,loc='lower center',ncol=4,frameon=False,fontsize=10.5);return f,ax
if __name__=='__main__':
    import sys
    for g,n,t,s,b in((mapa,'mapa_largo_alcance.png',sys.argv[1],'Cada punto, un texto en el molde de páginas del Voynich. Escala: +1 es el doble de lo esperado.',.2),(dist,'distancia_repeticiones.png',sys.argv[2],'Palabras raras y de frecuencia media, dentro de cada sección.',.21)):
        f,ax=g();f.text(.055,.955,t,fontsize=15,fontweight='bold',color=INK);f.text(.055,.91,s,fontsize=11,color=SEC2);f.subplots_adjust(left=.07,right=.985,top=.83,bottom=b,wspace=.07);f.savefig('../'+n,dpi=140);plt.close(f)
