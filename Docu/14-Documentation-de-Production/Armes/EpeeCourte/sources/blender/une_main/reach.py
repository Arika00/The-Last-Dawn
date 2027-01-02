import sys,importlib.util
from coups9 import *
def portee(c,R=1.0,a=.37,b=.60):
    best=0
    Q=[[fkea(c.pose(t))['epee']@Vector((0,y,0)) for y in np.linspace(.5,2.55,12)] for t in np.arange(a,b,.005)]
    for D in np.arange(3,7,.05):
        if any((math.hypot(p.x,p.z+D)<=R) and -2.6<=p.y<=1.6+R for q in Q for p in q): best=D
    return round(float(best),2)
def angle(c):
    T_=lambda t:fkea(c.pose(t))['epee']@Vector((0,2.56,0)); o=[]
    for t in(.40,.42,.44,.46,.48,.50):
        d=T_(t+.005)-T_(t-.005); o.append('%.2f:%.0f'%(t,deg(math.atan2(abs(d.x),abs(d.y)))))
    v=[round((T_(t+.004)-T_(t-.004)).length/.008) for t in np.arange(.02,.72,.03)]; return o,v
if __name__=='__main__':
    c=coup('DROITE'); print('portée',portee(c),*angle(c))
    T_=lambda t:fkea(c.pose(t))['epee']@Vector((0,2.56,0)); v=[((T_(t+.008)-T_(t-.008)).length/.016,t) for t in np.arange(.09,.40,.01)]; print('creux de vitesse avant la frappe: %.0f à %.2f'%min(v), ' sommet %.0f'%max((T_(t+.004)-T_(t-.004)).length/.008 for t in np.arange(.38,.52,.008)))
