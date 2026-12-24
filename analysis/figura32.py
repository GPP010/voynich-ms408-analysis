"""Section 32 figure (labels in English): bits shared by the two hands, Voynich against S1 with and without the neighbor rule. Usage: figura32.py SEED0 [SEED0 ...]"""
import sys
from regla32 import *
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'Helvetica','font.size':11,'text.color':'#0b0b0b','axes.labelcolor':'#52514e','xtick.color':'#52514e','ytick.color':'#0b0b0b','figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','savefig.facecolor':'#fcfcfb'})
if __name__=='__main__':
    O=[z for s0 in sys.argv[1:] for z in pickle.load(open(INT+f'voy32_{s0}.pkl','rb'))];x=cruza([bloqueB(b) for b in BLO],1,4000);G='#52514e'
    F=[('S1, no rule',[None],'#8a8984'),('S1 + simple rule',[(0,'sencilla'),(1,'sencilla')],'#2a78d6'),('S1 + fine rule',[(0,'fina'),(1,'fina')],'#1baf7a')];T={'familias':'Word families','parejas':'Specific pairs','sentido':'Direction'}
    f,A=plt.subplots(1,3,figsize=(11,4.9),sharey=True);f.subplots_adjust(left=.135,right=.985,top=.75,bottom=.17,wspace=.08);r=np.random.default_rng(1)
    for a,(e,_) in zip(A,EJ):
        for i,(n,K,c) in enumerate(F):
            v=np.concatenate([[o[k][e] for _,o in O] for k in K]);y=2-i;a.scatter(v,y+r.uniform(-.17,.17,len(v)),s=11,color=c,alpha=.35,lw=0,zorder=2);q=np.percentile(v,[2.5,97.5]);a.plot(q,[y-.3]*2,color=c,lw=2,zorder=3);a.plot([v.mean()],[y-.3],'o',ms=8,color=c,mec='#fcfcfb',mew=2,zorder=4)
        a.axvline(x[e],color='#0b0b0b',lw=2,zorder=5);a.set_title(T[e],loc='left',fontsize=12,weight='bold',pad=22);a.text(x[e],2.62,f'Voynich {x[e]:.1f}',ha='center',va='bottom',fontsize=10);a.set_ylim(-.6,2.6);a.set_yticks([2,1,0]);a.set_yticklabels([k[0] for k in F]);a.tick_params(length=0);a.grid(axis='x',color='#e8e7e3',lw=.8);a.set_axisbelow(True)
        for s in('top','right','left'):a.spines[s].set_visible(False)
        a.spines['bottom'].set_color('#c9c8c3')
    A[1].set_xlabel('Bits gained per 1,000 pairs when one hand predicts the other');f.text(.015,.965,sys.stdin.readline().strip(),fontsize=14,weight='bold',va='top');f.text(.015,.895,f'Each dot is one generated text without a message. Bar: middle 95 %. Rule learned on one hand only, applied to both.',color=G,va='top');f.savefig('../en_neighbor_rule.png',dpi=160)
