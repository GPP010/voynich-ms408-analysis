#!/usr/bin/env python3
"""Verify every SHA-256 seal in protocols/ and protocols/sealed-es/ without moving any file.
Manifests use the original Spanish layout: protocol files sat at the root, next to analisis/ and datos/."""
import glob,hashlib,os,re,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ok=0;bad=[]
for m in sorted(glob.glob('protocols/sealed-es/*.sha256.txt')+glob.glob('protocols/*.sha256.txt')):
    for line in open(m,encoding='utf-8'):
        r=re.match(r'([0-9a-f]{64})\s+\*?(\S+)',line)
        if not r:continue
        digest,name=r.groups()
        path=next((p for p in (os.path.join('protocols/sealed-es',name),name,re.sub('^analisis/','analysis/',re.sub('^datos/','data/',name))) if os.path.isfile(p)),None)
        if path and hashlib.sha256(open(path,'rb').read()).hexdigest()==digest:ok+=1
        else:bad.append((os.path.basename(m),name,'differs' if path else 'missing'))
print(ok,'seals match')
for b in bad:print('  NO MATCH:',*b)
sys.exit(1 if bad else 0)
