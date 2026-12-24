"""Lanza los controles sellados de corre23.py. El archivo sellado no importaba `filas` ni `SIT` de comienzo22.py; aqui solo se añaden."""
import corre23
from comienzo22 import filas,SIT
corre23.filas=filas;corre23.SIT=SIT
if __name__=='__main__':corre23.controles()
