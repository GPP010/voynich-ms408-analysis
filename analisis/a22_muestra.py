"""Fase 1: casos utiles por pagina para medir espacios (solo recuentos; no usa imagenes)."""
from textos import *
DEB={('r','a'),('s','a'),('l','a'),('l','k'),('o','l')};FIR={('y','o'),('y','q'),('n','C'),('n','S'),('n','o'),('n','q')}
if __name__=='__main__':
    _,meta=load();R=[]
    for lang in 'AB':
        c=defaultdict(Counter)
        for l in voy(lang):
            ws=l['ws'];p=c[l['page']];p['lin']+=1;p['pal']+=len(ws)
            for i,w in enumerate(ws):
                p['intra']+=len(w)-1
                if re.fullmatch('d?ai{1,3}n',w):
                    if i==0: p['d_ini']+=w[0]=='d'
                    else:
                        if w[0]=='a' and ws[i-1][-1] in 'rs': p['rs_aiin']+=1
                        if w[0]=='d' and ws[i-1][-1]=='y': p['y_daiin']+=1
                if i:
                    u=ws[i-1][-1],w[0];p['deb']+=u in DEB;p['fir']+=u in FIR;p['deb_dud']+=u in DEB and l['du'][i]
        for k,v in c.items(): R.append((lang,meta[k].get('H','?'),SEC[meta[k]['I']],k,v))
    for g in sorted({r[:3] for r in R}):
        q=sorted([r for r in R if r[:3]==g],key=lambda r:-min(r[4]['deb'],r[4]['fir']))[:5]
        for r in q: print(*r[:4],{k:r[4][k] for k in('lin','pal','deb','deb_dud','fir','rs_aiin','y_daiin','d_ini')})
