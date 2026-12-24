"""Verificacion automatica: cada transcripcion debe encajar mejor en su renglon que en los vecinos."""
from img_alinea import *
def g(a):
    F,G,M,Z=a;return viterbi(F,G,M,Z)[0]/len(F)
if __name__=='__main__':
    R,M,f,Fs,Zs=pickle.load(open(S+'al.pkl','rb'));J=[];K=[]
    for i,u in enumerate(R):
        for k,v in enumerate(R):
            if v['p']==u['p'] and v['tr']==u['tr'] and abs(v['n']-u['n'])<=2: J.append((Fs[k],u['G'],M,Zs[k]));K.append((i,v['n']-u['n']))
    with Pool(8) as P: r=P.map(g,J,8)
    # puntuacion por tira: se compara, para una misma tira, el texto propio con los textos vecinos
    D={};idx={(u['p'],u['tr'],u['n']):i for i,u in enumerate(R)}
    for (i,d),s in zip(K,r): u=R[i];D.setdefault((u['p'],u['tr'],u['n']+d),{})[-d]=s
    mal=[(k,{a:round(b,2) for a,b in sorted(v.items())}) for k,v in D.items() if max(v,key=v.get)!=0]
    m=[v[0]-max(b for a,b in v.items() if a) for v in D.values() if len(v)>1];print('tiras',len(D),'gana otro texto en',len(mal));print(*mal,sep='\n');print('margen mediano',np.median(m).round(2),'minimo',min(m).round(3))
