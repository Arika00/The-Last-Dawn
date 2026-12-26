import sys
from gestes_cc import *
S=[('DROITE',droite,(.37,.46,.53)),('GAUCHE',gauche,(.37,.47,.53)),('HAUT',haut,(.34,.46,.53)),('2 CLICS',imparable,(.68,.78,.87,.95))]
P=[];N=[]
for n,f,ts in S:
    c=f()
    for t in ts: P.append(fkea(c.pose(t))); N.append('%s %.2f'%(n,t))
planche(P,sys.argv[1],N,px=230,vues=('profil','face'))
