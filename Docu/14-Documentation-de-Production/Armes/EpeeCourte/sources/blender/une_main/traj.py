from reach import *
c=coup('DROITE'); T_=lambda t:fkea(c.pose(t))['epee']@Vector((0,2.56,0))
for t in np.arange(.14,.48,.02): p=T_(t); h=fkea(c.pose(t))['RH'].translation; print('%.2f pointe %5.2f %5.2f %5.2f  main %5.2f %5.2f %5.2f v %.0f'%(t,*p,*h,(T_(t+.005)-T_(t-.005)).length/.01))
