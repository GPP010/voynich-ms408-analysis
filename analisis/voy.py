"""Carga del Voynich (IVTFF, transliteracion ZL3b) y textos de control."""
import re, unicodedata, os
from collections import namedtuple
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','datos')
Tok=namedtuple('Tok','w page sec lang hand unit line pos n parstart sub')
SEC={'H':'Botanica','A':'Astronomica','C':'Cosmologica','Z':'Zodiaco','B':'Balnearia','P':'Farmaceutica','S':'Recetas','T':'Solo texto'}
def clean(s, comma=' '):
    s=re.sub(r'<->|<~>','.',s)
    s=re.sub(r'<[^>]*>','',s)
    while re.search(r'\[[^\[\]]*\]',s):
        s=re.sub(r'\[([^\[\]:]*)(:[^\[\]]*)?\]',r'\1',s)
    s=s.replace('{','').replace('}','').replace("'",'')
    s=re.sub(r'@\d+;','?',s)
    s=s.replace(',',comma).replace('.',' ')
    return s.lower().split()
def load(comma=' '):
    toks=[];meta={}
    for l in open(os.path.join(D,'ZL3b-n.txt'),encoding='latin-1'):
        m=re.match(r'^<(f\w+)>\s+<!(.*)>',l)
        if m:
            meta[m[1]]=dict(re.findall(r'\$(\w)=(\w)',m[2])); continue
        m=re.match(r'^<(f\w+)\.(\w+),(.)(\w)(\w)[^>]*>\s+(.*)$',l)
        if not m: continue
        pg,ln,_,unit,sub,txt=m.groups(); v=meta[pg]; ws=clean(txt,comma)
        for i,w in enumerate(ws):
            toks.append(Tok(w,pg,v.get('I','?'),v.get('L','-'),v.get('H','?'),unit,ln,i,len(ws),'<%>' in txt,sub))
    return toks,meta
MULTI=[('cth','T'),('ckh','K'),('cph','P'),('cfh','F'),('ch','C'),('sh','S')]
def compact(w):
    for a,b in MULTI: w=w.replace(a,b)
    return w
def compact2(w):
    w=compact(w)
    for a,b in [('iiin','M'),('iin','N'),('in','I'),('iir','R'),('ir','J'),('eee','3'),('ee','E'),('qo','Q')]: w=w.replace(a,b)
    return w
FILES={'Latin':'pg218.txt','Italiano':'pg1000.txt','Espanol':'pg2000.txt','Ingles medio':'pg2383.txt'}
def control(name):
    t=open(os.path.join(D,FILES[name]),encoding='utf-8-sig').read()
    a=re.search(r'\*\*\* ?START[^\n]*\n',t); b=re.search(r'\*\*\* ?END',t)
    t=t[a.end():b.start()]
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    if name=='Latin': t=t.replace('j','i').replace('v','u')
    ws=re.findall(r'[a-z]+',t)
    return ws[len(ws)//20:]   # saltar preliminares
