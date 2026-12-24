"""chol/chedy y otras variantes: depende del final de la palabra anterior o del inicio de la siguiente? y es chedy o la q- siguiente quien manda?"""
from textos import *
L0={'B':voy('B'),'A':voy('A')}
def fichas(L,f,mod=None):
    T=[]
    for l in L:
        ws=l['ws'];d=l['du'];n=len(ws)
        for j in range(1,n-1):
            if d[j] or d[j+1] or '?' in ws[j-1]+ws[j]+ws[j+1]: continue
            z=f(ws[j])
            if z: T.append(dict(st=z[0],y=z[1],fold=l['fold'],page=l['page'],sec=l['sec'],SEC=['s'+l['sec']],POS=[],p=ws[j-1],q=(mod or (lambda w:w))(ws[j+1])))
    c=defaultdict(Counter)
    for x in T:c[x['st']][x['y']]+=1
    return [x for x in T if min(c[x['st']][0],c[x['st']][1])>=3]
def g(T,lado):
    for x in T: x['V']=(x['p'] if 'a' in lado else '#',x['q'] if 's' in lado else '#','#','#')
    fo=folds(T);b=cv(T,['SEC'],fo);h=cv(T,[],fo);return 100*(b-cv(T,['SEC','UNION'],fo))/h
def linea(n,T):
    if len(T)<150: print(f'  {n:26s} n={len(T)} (insuficiente)');return
    r=random.Random(3);S=T if len(T)<=1500 else r.sample(T,1500);a,s=g(S,'a'),g(S,'s');z=[]
    for lado in 'as':
        k='p' if lado=='a' else 'q';w=[]
        for _ in range(19):
            d=defaultdict(list)
            for i,x in enumerate(S): d[x['page']].append(i)
            U=[dict(x) for x in S]
            for ix in d.values():
                j=ix[:];r.shuffle(j)
                for u,v in zip(ix,j):U[u][k]=S[v][k]
            w.append(g(U,lado))
        z.append(max(w))
    print(f'  {n:26s} n={len(T):5d} %y={100*sum(x["y"] for x in T)/len(T):3.0f} | anterior {a:5.1f} (max azar {z[0]:4.1f}) | siguiente {s:5.1f} (max azar {z[1]:4.1f})')
quita=lambda p:(lambda w:(w[len(p):],1) if w.startswith(p) and len(w)>len(p) else (w,0))
CH=en(('C','S'),suf('ol','edy'))
if __name__=='__main__':
    V=[('chol/chedy, shol/shedy',CH),('raiz+ol/edy (todas)',suf('ol','edy')),('ch+ey / ch+edy',en(('C','S'),suf('ey','edy'))),('chor / chol',en(('C','S'),suf('or','ol'))),('chedy / chdy',en(('C','S'),suf('edy','dy'))),('raiz+ar / al',suf('ar','al')),('raiz+aiin / ain',suf('aiin','ain')),('raiz+eedy / edy',suf('eedy','edy')),
     ('q-: ok.. / qok..',lambda w:(w[1:],1) if w[:2]=='qo' else (w,0) if w[0]=='o' else None),('o-: k,t.. / ok,ot..',lambda w:(w[1:],1) if w[0]=='o' and w[1:2] in('k','t') else (w,0) if w[0] in 'kt' else None),('y-: X / yX',quita('y')),('l-: X / lX',quita('l')),('ch- / sh-',lambda w:(w[1:],int(w[0]=='S')) if w[0] in 'CS' and len(w)>1 else None),('d-: X / dX',quita('d'))]
    for lang in 'BA':
        print('Currier',lang,': % de incertidumbre eliminada por el signo pegado, tras seccion y mano')
        for n,f in V: linea(n,fichas(L0[lang],f))
    print('\nchol/chedy en B: % -edy segun el signo vecino')
    T=fichas(L0['B'],CH)
    for k,nm in (('p','final de la anterior'),('q','inicio de la siguiente')):
        c=defaultdict(lambda:[0,0])
        for x in T:c[x[k][-1] if k=='p' else x[k][0]][x['y']]+=1
        print('  ',nm,{a:f'{100*v[1]/sum(v):.0f}% ({sum(v)})' for a,v in sorted(c.items(),key=lambda q:-sum(q[1])) if sum(v)>=20})
    print('\nQuien manda: se borra la q- de la palabra siguiente (qok.. -> ok..) y luego tambien su d-')
    for n,m in (('original',None),('sin q-',lambda w:w[1:] if w[:2]=='qo' else w),('sin q- ni d-',lambda w:(lambda v:v[1:] if v[0]=='d' and len(v)>1 else v)(w[1:] if w[:2]=='qo' else w))): U=fichas(L0['B'],CH,m);print(f'   {n:14s} siguiente {g(U,"s"):.1f}')
    for s in('B2','S3'): U=[x for x in T if x['sec']==s];print('   seccion',s,'n',len(U),'anterior %.1f siguiente %.1f'%(g(U,'a'),g(U,'s')))
    print('   final anterior de dos signos:',{a:f'{100*v[1]/sum(v):.0f}% ({sum(v)})' for a,v in sorted((lambda c:[c.setdefault(x['p'][-2:],[0,0]).__setitem__(x['y'],c[x['p'][-2:]][x['y']]+1) for x in T] and c)({}).items(),key=lambda q:-sum(q[1]))[:9]})
