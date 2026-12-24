"""Figuras de la seccion 16 (lee intermedios/hab16.pkl y cam16.pkl)."""
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt,pickle,numpy as np,math
BG='#fcfcfb';INK='#0b0b0b';SU='#52514e';AZ='#2a78d6';VE='#1baf7a';AM='#eda100';MO='#4a3aa7'
D=pickle.load(open('intermedios/hab16.pkl','rb'));HA=[('dudosos','Espacios dudosos'),('m_cierre','-m al cierre de renglón'),('horca_1a','Horcas en primera línea'),('raros','Signos raros y ligaduras'),('d_inicial','d- inicial')]
fig,ax=plt.subplots(figsize=(10.6,5.6),dpi=150);fig.patch.set_facecolor(BG);ax.set_facecolor(BG);[s.set_visible(False) for s in ax.spines.values()];ax.tick_params(length=0,colors=SU)
L2=math.log(2);ax.axvspan(-L2,L2,color='#efeeea',lw=0,zorder=0);ax.axvline(0,color='#b9b8b2',lw=1.2,zorder=1)
S=[('Botánica de O y Q',D['l'],AZ,'o',-.24,True),('Farmacéutica de O y S',D['p'],AM,'s',0,True),('Botánica B (referencia)',D['ref']['H2'],INK,'D',.24,False)]
for n,m,c,k,dy,lleno in S:
    for i,(h,_) in enumerate(HA):v=m[h];ax.plot([v['d']-1.645*v['se'],v['d']+1.645*v['se']],[i+dy]*2,color=c,lw=2,alpha=.9 if lleno else .55,zorder=2,solid_capstyle='round')
    ax.scatter([m[h]['d'] for h,_ in HA],[i+dy for i in range(5)],s=78,c=c if lleno else BG,edgecolors=BG if lleno else c,linewidths=1.6,marker=k,zorder=3,label=n)
ax.set_yticks(range(5));ax.set_yticklabels([n for _,n in HA],fontsize=11,color=INK);ax.set_ylim(4.65,-.6);t=[1/16,1/8,1/4,1/2,1,2,4];ax.set_xticks([math.log(x) for x in t]);ax.set_xticklabels(['÷16','÷8','÷4','÷2','igual que A–G','×2','×4']);ax.set_xlim(math.log(1/12),math.log(5.2))
ax.set_xlabel('Cambio frente a la Botánica de A–G (razón de probabilidades; intervalos del 90 %; franja gris: entre la mitad y el doble)',color=SU,fontsize=9.4)
ax.legend(frameon=False,loc='upper left',bbox_to_anchor=(-.01,1.09),ncol=3,fontsize=9.8,labelcolor=INK,handletextpad=.3)
fig.text(.015,.95,'En O–S solo cambia con claridad la d- inicial, y va hacia Currier B',fontsize=13.5,weight='bold',color=INK);fig.subplots_adjust(left=.205,right=.985,top=.855,bottom=.11);fig.savefig('../habitos_tanda.png',facecolor=BG);plt.close()
C=pickle.load(open('intermedios/cam16.pkl','rb'));fig,ax=plt.subplots(figsize=(10.6,6),dpi=150);fig.patch.set_facecolor(BG);ax.set_facecolor(BG);[s.set_visible(False) for s in ax.spines.values()];ax.tick_params(length=0,colors=SU);ax.grid(color='#e9e8e4',lw=.7);ax.set_axisbelow(True);ax.axhline(0,color='#c9c8c3',lw=1)
Z=[('Pesos de piezas al azar',VE,'-','Otros pesos para las mismas piezas',(.214,-.0028),'right'),('Pesos de piezas hacia B',VE,'--','Pesos hacia Currier B',(.028,-.0031),'left'),('Reglas de ortografía al azar',AZ,'-','Reescribir con reglas\nal azar',(.222,.0312),'left'),('Reglas como las de O–S',AZ,'--','Reescribir con reglas\ncomo las de O–S',(.131,.0262),'right'),('Mezcla con palabras de B',MO,'-','Mezclar palabras de B',(.199,.0262),'left'),('Relevo de palabras enteras',AM,'-','Cambiar palabras enteras',(.016,.0375),'left'),('Latín: otra proporción de grafías','#52514e',':','Latín con otra ortografía',(.043,.0033),'left')]
for n,c,ls,lab,p,ha in Z:q=C[n];ax.plot(q[:,0],q[:,1],color=c,ls=ls,lw=2,marker='o',ms=6,mec=BG,zorder=3);ax.text(*p,lab,fontsize=9.2,color=INK,ha=ha,va='center')
R=C['REAL'];ax.scatter([R[:,0].mean()],[R[:,1].mean()],s=170,marker='D',c=INK,edgecolors=BG,linewidths=1.5,zorder=6);ax.annotate('Voynich real:\nBotánica A–G / Farmacéutica',(R[:,0].mean(),R[:,1].mean()),xytext=(12,9),textcoords='offset points',fontsize=9.6,weight='bold',color=INK)
f=lambda d:plt.FuncFormatter(lambda v,_:f'{v:.{d}f}'.replace('.',',').replace('-','−'));ax.xaxis.set_major_formatter(f(2));ax.yaxis.set_major_formatter(f(2));ax.set_xlim(-.035,.275);ax.set_ylim(-.005,.04);ax.set_yticks([0,.01,.02,.03,.04]);ax.set_xlabel('Lo que dicen las piezas sobre el grupo (bits por palabra)',color=SU);ax.set_ylabel('Lo que añade la palabra entera (bits por palabra)',color=SU)
fig.text(.015,.95,'Solo repesar las piezas las mueve tanto sin tocar las palabras enteras',fontsize=13.5,weight='bold',color=INK);fig.subplots_adjust(left=.08,right=.985,top=.925,bottom=.09);fig.savefig('../que_mueve_piezas.png',facecolor=BG)
