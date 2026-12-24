"""Seccion 22: texto corrido por parrafos completos (todos los renglones, tambien los cortos), con hoja, variedad, mano y zona"""
from virgen21 import *
def parrafos():
    """lista de parrafos: dict(lang,mano,sec,page,hoja,L=[renglones], ab: abre de verdad, ci: cierra de verdad)"""
    o=[];cur=None
    for l in loci():
        if l['tipo']!='P' or l['lang'] not in 'AB':cur=None;continue
        if cur is None or l['ini'] or cur['page']!=l['page'] or cur['ci']:
            cur=dict(lang=l['lang'],mano=l['mano'],sec=l['sec'],page=l['page'],hoja=l['hoja'],L=[],ab=l['ini'],ci=False);o.append(cur)
        cur['L'].append(l);cur['ci']=l['fin']
    return o
def pares(P):
    """por parrafo, parejas (palabra anterior, palabra siguiente) de cada clase de vecindad"""
    o=defaultdict(list)
    for q,p in enumerate(P):
        for j,l in enumerate(p['L']):
            ws,sp=l['ws'],l['sep']
            for i in range(1,len(ws)):
                if ok(ws[i-1]) and ok(ws[i]):o['dibujo' if sp[i]=='|' else 'dudoso' if sp[i]==',' else 'dentro'].append((q,ws[i-1],ws[i]))
                if i>1 and ok(ws[i-2]) and ok(ws[i]) and sp[i]==sp[i-1]=='.':o['a dos palabras'].append((q,ws[i-2],ws[i]))
            if j+1<len(p['L']):
                n=p['L'][j+1]
                if ok(ws[-1]) and ok(n['ws'][0]):o['entre renglones'].append((q,ws[-1],n['ws'][0]))
    return o
if __name__=='__main__':
    P=parrafos();print(len(P),'parrafos',sum(len(p['L']) for p in P),'renglones | abren',sum(p['ab'] for p in P),'cierran',sum(p['ci'] for p in P),'| renglones por parrafo',Counter(min(len(p['L']),12) for p in P))
    for v in 'AB':Q=[p for p in P if p['lang']==v];print(v,len(Q),'hojas',len({p['hoja'] for p in Q}),{k:len(x) for k,x in pares(Q).items()},Counter((p['sec'],p['mano']) for p in Q).most_common(12))
    print('ultimas de parrafo con cierre marcado y 3 o mas palabras',sum(p['ci'] and len(p['L'][-1]['ws'])>=3 for p in P),'| subtipos',Counter(l['sub'] for p in P for l in p['L']).most_common(8))
