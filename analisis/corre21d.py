"""Envoltorio de corre21b.py (sellado): 'import *' no trae los nombres que empiezan por '_' y le faltaba duelo21._f. No cambia nada mas."""
import sys,duelo21,corre21b
corre21b._f=duelo21._f
if __name__=='__main__':corre21b.final(sys.argv[2]) if sys.argv[1]=='final' else corre21b.tabla()
