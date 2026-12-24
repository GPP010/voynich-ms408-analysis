"""Tinta y renglones. Los bloques de texto (ROI) se fijan a mano en coordenadas de una vista 900x1240; el resto es automatico."""
import cv2,numpy as np,glob,os,re,json
from voy import load,compact,clean
IMG=os.path.expanduser('~/Downloads/manuscrito voynich/imagenes/')
FO=['f1v','f99r','f58v','f39v','f76v','f105v','f113v','f66r']
# bloque: (lineas desde,hasta en numeracion de parrafo P de la pagina, trozo antes(0)/despues(1) del dibujo, y0,y1, x izq arriba, x izq abajo, x der arriba, x der abajo)
BLO={'f105v':[(1,38,0,72,985,142,142,852,835)],
 'f113v':[(1,49,0,80,1072,138,178,828,800)],
 'f58v':[(1,39,0,103,945,285,285,832,825)],
 'f66r':[(1,32,0,98,888,122,132,738,725)],
 'f1v':[(1,4,0,620,712,178,178,385,378),(1,4,1,640,733,498,498,808,808),(5,10,0,748,915,165,172,462,466),(5,10,1,772,925,486,486,798,798)],
 'f39v':[(1,6,0,120,262,188,198,802,790),(7,14,0,822,985,210,210,506,490),(7,13,1,815,962,570,595,803,803)],
 'f76v':[(1,6,0,88,212,203,208,714,692),(1,6,1,78,198,744,750,852,852),(7,9,0,205,300,203,203,852,850),(10,15,0,292,430,232,228,850,845),(16,24,0,452,645,238,243,848,835),(25,33,0,662,868,248,272,840,845),(34,41,0,862,1036,288,318,860,860)],
 'f99r':[(1,4,0,262,362,140,140,795,795),(5,8,0,488,592,160,160,775,770),(9,12,0,705,800,150,150,790,770),(13,18,0,985,1142,118,122,700,690)]}
def lee(p): return cv2.imread(glob.glob(IMG+p+'_*.jpg')[0])
def base(im,win=91):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32);m=cv2.boxFilter(g,-1,(win,win));return g,m,np.sqrt(np.maximum(cv2.boxFilter(g*g,-1,(win,win))-m*m,0)),cv2.GaussianBlur(g,(0,0),.8)
def tinta(im,k=.06,um=22):
    """Sauvola con k bajo + contraste minimo um con el fondo (primera pasada 22; definitiva, otsu() de la pagina).
    Histeresis: un pixel debil (0,6 um) cuenta si esta unido a tinta clara (um). El fondo se estima sin la tinta, para que un borron no tape al vecino."""
    g,m,s,g1=base(im);w=(m-g1<8).astype(np.float32);m2=cv2.blur(g*w,(91,91))/np.maximum(cv2.blur(w,(91,91)),.02);d=m2-g1
    lo=(g1<m2*(1+k*(s/128-1)))&(d>.6*um);n,lab=cv2.connectedComponents(lo.astype(np.uint8),connectivity=8);f=np.bincount(lab[d>um],minlength=n)>=4;f[0]=False;b=f[lab]
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);H,S,V=[h[...,i].astype(int) for i in range(3)]
    pig=((H>32)&(H<135)&(S>70))|((S>150)&(V>95)&((H<9)|(H>172)))
    b&=~pig;n,lab,st,_=cv2.connectedComponentsWithStats(b.astype(np.uint8),connectivity=8);ok=st[:,4]>=30;ok[0]=False
    return ok[lab]
def otsu(im,L):
    """umbral que mejor separa tinta y pergamino dentro de los renglones de la pagina"""
    g,m,s,g1=base(im);w=(m-g1<8).astype(np.float32);d=cv2.blur(g*w,(91,91))/np.maximum(cv2.blur(w,(91,91)),.02)-g1;V=np.concatenate([d[int(y)-15:int(y)+16,x] for _,n,xs,ys,l,r in L for x,y in zip(xs,ys) if l<=x<=r and x<d.shape[1]])
    v=np.clip(V,0,150).astype(np.uint8);o,_=cv2.threshold(v[:,None],0,255,cv2.THRESH_OTSU);return o,float(np.median(V[V>=o])),float((V>=o).mean())
def lineas_txt():
    """lineas P de cada folio: lista de trozos separados por dibujo; cada trozo = lista de (palabra, dudoso_antes)"""
    d={p:[] for p in FO}
    for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','datos','ZL3b-n.txt'),encoding='latin-1'):
        m=re.match(r'^<(f\w+)\.(\w+),(.)(\w)(\w)[^>]*>\s+(.*)$',l)
        if not m or m[1] not in d or m[4]!='P': continue
        tr=[]
        for s in re.split(r'<->|<!gap>',m[6]):
            ws=clean(s,' ~');tr.append([(compact(w.replace('~','')),w[0]=='~') for w in ws if w.replace('~','')])
        d[m[1]].append((m[2],tr))
    return d
# altura (px) del cuerpo de cada renglon cerca de su comienzo, leida a mano sobre una cuadricula; (x de anclaje, lista). Unica intervencion manual.
ANC={('f105v',0):(530,[276,334,402,464,532,589,651,757,816,879,939,1002,1072,1149,1214,1266,1319,1386,1434,1516,1582,1638,1721,1791,1876,1956,2019,2084,2161,2231,2311,2393,2476,2541,2621,2686,2771,2866]),
('f113v',0):(518,[293,343,386,450,510,556,610,665,713,783,843,886,948,1008,1063,1120,1178,1258,1310,1365,1436,1486,1540,1590,1666,1720,1774,1825,1885,1947,2007,2065,2144,2195,2249,2307,2357,2422,2487,2542,2602,2672,2725,2785,2872,2920,3012,3065,3127]),
('f58v',0):(1055,[415,475,533,603,653,713,768,841,903,971,1028,1081,1131,1181,1238,1298,1358,1428,1493,1555,1612,1660,1757,1817,1872,1929,1984,2032,2190,2250,2319,2380,2427,2527,2585,2652,2710,2770,2845]),
('f66r',0):(470,[352,422,487,557,615,677,742,812,880,940,1010,1072,1132,1255,1327,1395,1460,1585,1661,1731,1815,1883,1960,2041,2111,2203,2281,2348,2413,2483,2548,2605]),
('f76v',0):(746,[388,448,498,565,630,688]),('f76v',1):(2430,[269,336,396,464,522,579]),('f76v',2):(746,[756,821,898]),('f76v',3):(815,[1002,1054,1114,1172,1226,1289]),
('f76v',4):(856,[1451,1506,1556,1618,1671,1733,1793,1853,1913]),('f76v',5):(900,[2066,2126,2179,2239,2314,2381,2448,2513,2584]),('f76v',6):(1000,[2665,2720,2778,2828,2888,2948,3012,3075]),
('f99r',0):(560,[853,940,997,1058]),('f99r',1):(590,[1521,1601,1666,1731]),('f99r',2):(560,[2177,2252,2323,2378]),('f99r',3):(464,[3080,3152,3220,3282,3365,3433]),
('f39v',0):(712,[445,511,565,628,706,770]),('f39v',1):(782,[2533,2591,2648,2706,2773,2836,2895,2955]),('f39v',2):(1965,[2535,2594,2655,2712,2769,2827,2897]),
('f1v',0):(650,[1913,1993,2060,2133]),('f1v',1):(1711,[1992,2065,2140,2197]),('f1v',2):(624,[2342,2417,2495,2580,2658,2730]),('f1v',3):(1604,[2400,2475,2546,2628,2700,2793])}
if os.environ.get('LOTE')=='2': from img_lote2 import FO,BLO,ANC,FIJO
else: FIJO={}
def bloque(E,W,H,b,anc):
    """sigue los renglones a la vez, por franjas, desde las alturas de anclaje. Devuelve (n,xs,ys,L,R) por renglon"""
    a,z,_,y0,y1,la,lb,ra,rb=b;N=z-a+1;sx,sy=W/900,H/1240;y0,y1=y0*sy,y1*sy
    x0,x1=int(min(la,lb)*sx)-20,int(max(ra,rb)*sx)+10;ax,ay=anc;ay=np.array(ay,float);assert len(ay)==N
    F=cv2.blur(np.maximum(E,-.15),(150,3));K=np.arange(-12,13);st=25
    def paso(x,y,pen):
        x=int(np.clip(x,0,W-1));C=np.stack([F[np.clip(np.round(y+k).astype(int),0,H-1),x] for k in K],1);m1=40 if N==1 else 0;C=C/(F[int(y.min())-m1:int(y.max())+1+m1,x].max()+1e-3)-pen*(K/12.)**2
        D=C.copy();B=np.zeros((N,len(K)),int);P=((K[:,None]-K[None])/12.)**2
        for n in range(1,N): q=D[n-1][None]-1.2*P;B[n]=q.argmax(1);D[n]=C[n]+q.max(1)
        k=[int(D[-1].argmax())]
        for n in range(N-1,0,-1): k.append(B[n][k[-1]])
        return K[np.array(k[::-1])].astype(float)
    y=ay+paso(ax,ay,.6);Y={ax:y}
    for s in (1,-1):
        c=y.copy();m=np.zeros(N);x=ax
        while x0<x+s*st<x1:
            x+=s*st;d=paso(x,c+m,.5);c=c+m+.55*d;m=np.clip(m+.18*d,-4,4);m=.7*m+.3*cv2.blur(m[:,None].astype(np.float32),(1,5))[:,0];Y[x]=c.copy()
    X=np.array(sorted(Y));T=np.stack([Y[x] for x in X],1);xs=np.arange(x0,x1,8);out=[]
    for n in range(N):
        p=np.pad(T[n],4,mode='reflect',reflect_type='odd');t=np.convolve(p,np.ones(9)/9,'valid');f=(T[n].mean()-y0)/(y1-y0)
        out.append((a+n,xs,np.interp(xs,X,t),(la+f*(lb-la))*sx,(ra+f*(rb-ra))*sx))
    return out
def energia(b): 
    f=b.astype(np.float32);return cv2.GaussianBlur(f,(1,0+31),0,sigmaY=7)-cv2.GaussianBlur(f,(1,121),0,sigmaY=22)
def todas():
    from multiprocessing import Pool
    with Pool(4) as P: return dict(zip(FO,P.map(una,FO,1)))
def una(p):
    cv2.setNumThreads(1);im=lee(p);b=tinta(im);H,W=b.shape;E=energia(b);L=[(q[2][l[0]] if isinstance(q[2],dict) else q[2],)+l for i,q in enumerate(BLO[p]) for l in bloque(E,W,H,q,ANC[p,i])]
    for (q,i),pt in FIJO.items():
        if q==p:
            n=BLO[p][i][0];L=[(t,k,xs,np.interp(xs,[a*W/900 for a,_ in pt],[b for _,b in pt]) if (t,k)==(BLO[p][i][2],n) else ys,l,r) for t,k,xs,ys,l,r in L]
    o,ti,fr=otsu(im,L);print(p,'otsu',o,'contraste tinta',round(ti,1),'fraccion',round(fr,2),flush=True);return im,tinta(im,um=1.1*o),L
if __name__=='__main__':
    S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'intermedios','l2' if os.environ.get('LOTE')=='2' else '','');T=lineas_txt();print({p:len(v) for p,v in T.items()})
    for p,(im,b,L) in todas().items():
        v=im.copy()
        for tr,n,xs,ys,l,r in L:
            k=(xs>=l)&(xs<=r);pts=np.stack([xs[k],ys[k]],1).astype(np.int32);cv2.polylines(v,[pts],False,(0,0,255) if n%2 else (255,0,0),2);cv2.putText(v,str(n),(int(pts[0][0])-60,int(pts[0][1])+12),0,1.1,(0,120,0),3)
        y=[q for l in L for q in (l[3].min(),l[3].max())];v=v[max(0,int(min(y))-70):int(max(y))+70];x=[q for l in L for q in (l[2].min(),l[2].max())];v=v[:,max(0,min(x)-90):max(x)+60];cv2.imwrite(S+'l_'+p+'.jpg',cv2.resize(v,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA),[1,82])
