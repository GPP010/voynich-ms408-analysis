"""Recortes por percentil (P10..P90) de los 20 folios: y|lk, y|l+baja, y|t, n,r|horca, o|l sola. LOTE decide el lote; se unen al final."""
import sys
from img_mapa import *
import cv2
def corta(lote):
    from img_ver import IMS,lee;from img_alinea import S
    R=pickle.load(open(S+'hu.pkl','rb'))[0];C={}
    for i,(k,q) in enumerate(ELE):
        if q['lote']!=lote:continue
        u=R[q['u']];im=IMS.setdefault(u['p'],lee(u['p']));x=q['x']+u['x0'];y=int(u['Y'][min(q['x'],len(u['Y'])-1)]);c=cv2.copyMakeBorder(im,80,80,140,140,cv2.BORDER_REPLICATE)[y+80-56:y+80+40,x+140-100:x+140+100];C[i]=cv2.resize(c,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC)
    pickle.dump(C,open(D_+f'rec{lote}.pkl','wb'))
se=lambda q:q['w'][1] if len(q['w'])>1 else '-'
GR=[('y | lk, lt',[q for q in sel('y','l') if se(q) in 'kt']),('y | l+baja',[q for q in sel('y','l') if se(q) in 'oeaCS']),('y | k',sel('y','k')),('y | t,p,f',sel('y','tpf')),('n,r | horca',sel('nr','ktpf')),('o | l sola',[q for q in sel('o','l') if se(q)=='-'])];ELE=[]
for k,z in GR:
    z=sorted([q for q in z if np.isfinite(q['Dnuc'])],key=lambda q:(q['Dnuc'],q['p'],q['n'],q['j']));ELE+=[(k,z[int(round(pc/100*(len(z)-1)))]) for pc in(10,30,50,70,90)]
if sys.argv[1]!='une':corta(int(sys.argv[1]));sys.exit()
C={**pickle.load(open(D_+'rec1.pkl','rb')),**pickle.load(open(D_+'rec2.pkl','rb'))};T=[]
for i in range(0,len(ELE),5):
    k,z=GR[i//5];h=np.full((187,170,3),255,np.uint8);cv2.putText(h,k,(10,64),0,.75,(30,30,30),2,cv2.LINE_AA);v=[q['Dnuc'] for q in z if np.isfinite(q['Dnuc'])];cv2.putText(h,f'n = {len(v)}',(10,94),0,.55,(90,90,90),1,cv2.LINE_AA);cv2.putText(h,f'mediana {np.median(v):.2f}'.replace('.',','),(10,118),0,.5,(90,90,90),1,cv2.LINE_AA);F=[h]
    for j in range(5):
        q=ELE[i+j][1];s=np.full((43,300,3),255,np.uint8);w=q['Dnuc']*q['W']*1.5/2;cv2.rectangle(s,(int(150-w),5),(int(150+w),10),(214,120,42),-1);cv2.putText(s,f"P{(10,30,50,70,90)[j]}: {q['Dnuc']:.2f}{' dudoso' if q['e']==2 else ''} ({q['p']}, r.{q['n']})".replace('.',',',1),(6,33),0,.5,(60,60,60),1,cv2.LINE_AA);F.append(cv2.copyMakeBorder(np.vstack([C[i+j],s]),0,0,6,0,cv2.BORDER_CONSTANT,value=(255,255,255)))
    T.append(np.hstack(F))
v=np.vstack(T);tt=np.full((46,v.shape[1],3),255,np.uint8);cv2.putText(tt,'20 folios (exploratorio): espacios por percentil. Barra azul = hueco medido en la franja central',(14,30),0,.7,(30,30,30),1,cv2.LINE_AA);cv2.imwrite('../recortes_horcas_lk.png',np.vstack([tt,v]));print(v.shape)
