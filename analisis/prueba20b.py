from corre20b import *
import time
def g(q):t=time.time();par={('A',0):FAM[q][0],('B',0):FAM[q][0]};L=[haz20(q[0][0],q[1],v,0,99,'ajuste',**FAM[q][3])[0] for v in 'AB'];return q,round(time.time()-t,1),sum(map(len,L))
if __name__=='__main__':
    with Pool(8) as p:print(p.map(g,list(FAM),chunksize=1))
