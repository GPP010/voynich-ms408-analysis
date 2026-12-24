"""Figura: hueco bruto por pareja; cada punto es una union real."""
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from img_parejas import *
C=dict(junto='#2a78d6',seguro='#1baf7a',dudoso='#eda100');INK='#0b0b0b';SEC='#52514e'
G=[('o·l',['ol']),('l·k',['lk']),('l·a',['la']),('s·a',['sa']),('r·a',['ra']),None,('y,r,n|k',['yk','rk','nk']),('n,y,d|a',['na','ya','da']),('y,l,r|l',['yl','ll','rl']),None,('n,y|o',['no','yo']),('n|ch,sh',['nC','nS'])]
fig,ax=plt.subplots(figsize=(10.5,7.4),dpi=150);fig.patch.set_facecolor('#fcfcfb');ax.set_facecolor('#fcfcfb');y=0;T=[];rn=np.random.default_rng(1)
for i,g in enumerate(G):
    if g is None: y+=.75;continue
    t,ks=g;weak=i<5
    for nm,sel,off in ([('junto',0,-.24)] if weak else [])+[('seguro',1,.16 if weak else 0),('dudoso',2,.16 if weak else 0)]:
        x=np.array([q['g'] for q in ok if q['k'] in ks and q['e']==sel and id(q) not in MAL])
        if len(x):ax.scatter(np.minimum(x,2.45),y+off+rn.uniform(-.13,.13,len(x)),s=15,color=C[nm],alpha=.62,lw=0,zorder=2,marker='D' if nm=='dudoso' else 'o')
    for sel,off in ([((0,),-.24)] if weak else [])+[((1,2),.16 if weak else 0)]:
        x=[q['g'] for q in ok if q['k'] in ks and q['e'] in sel and id(q) not in MAL];m=np.mean(x);ax.plot([m,m],[y+off-.19,y+off+.19],color=INK,lw=2.4,zorder=3);ax.text(2.53,y+off,f"{m:.2f}".replace('.',',')+f"  (n {len(x)})",va='center',fontsize=8.5,color=INK if sel!=(0,) else SEC)
    T.append((y,t));y+=1.05 if weak else .85
ax.set_yticks([a for a,_ in T]);ax.set_yticklabels([b for _,b in T],fontsize=11,color=INK);ax.set_ylim(y-.3,-.95);ax.set_xlim(-.06,2.5)
for yy,t in((-.62,'PAREJAS DÉBILES'),(T[5][0]-.62,'OTROS ESPACIOS ANTE LAS MISMAS LETRAS'),(T[8][0]-.62,'FIRMES')):ax.text(0,yy,t,fontsize=8.5,color=SEC,weight='bold',va='center')
ax.text(2.53,-.62,'media',fontsize=8.5,color=SEC,weight='bold',va='center');ax.grid(axis='x',color='#e1e0d9',lw=.8,zorder=0);ax.tick_params(length=0,colors=SEC);[s.set_visible(False) for s in ax.spines.values()]
ax.set_xlabel('Hueco entre tintas (anchos medios de signo; lo que pasa de 2,45 se dibuja en el borde)',fontsize=9.5,color=SEC)
ax.xaxis.set_major_formatter(lambda v,_:f'{v:.1f}'.replace('.',','))
h=[plt.Line2D([],[],marker=m,ls='',color=C[k],ms=6) for k,m in(('junto','o'),('seguro','o'),('dudoso','D'))]+[plt.Line2D([],[],color=INK,lw=2.4)]
fig.legend(h,['Transcrito unido','Espacio seguro','Espacio dudoso','Media'],loc='upper left',bbox_to_anchor=(.095,.925),ncol=4,frameon=False,fontsize=9,labelcolor=SEC)
fig.text(.1,.95,'Ante a y k el espacio es más estrecho, también fuera de las parejas débiles',fontsize=13,color=INK,weight='bold');fig.subplots_adjust(left=.1,right=.86,top=.885,bottom=.075);fig.savefig('../huecos_por_pareja.png',facecolor=fig.get_facecolor())
