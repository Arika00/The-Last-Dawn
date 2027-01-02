import coups_cc as cc_, sys, importlib
from coups_cc import *
L0=dict(gx=g((.20,-1.62),(.31,-1.86),(.40,-1.42),(.48,-1.08),(.60,-1.06),(.74,-1.12)),gy=g((.20,1.24),(.31,1.16),(.40,.74),(.48,.30),(.60,.28),(.74,.80)),gz=g((.20,-.92),(.31,-.72),(.40,-.62),(.48,-.34),(.60,-.30),(.74,-.70)),
 cl=g((.20,-1.1),(.31,-.9),(.40,-.1),(.48,.5),(.60,.5),(.78,-.8)),ci=g((.20,.5),(.31,.5),(.40,.4),(.48,.3),(.60,.3),(.78,.45)))
orig=Clip.__init__
def avec(L):
    def init(s,n,d,g0,g1=None,coupe=None,lam=2.0e-6,**p):
        if n=='ESTOC': p={**p,**L}
        orig(s,n,d,g0,g1,coupe,lam,**p)
    Clip.__init__=init
    try: return milieu()
    finally: Clip.__init__=orig
if __name__=='__main__':
    for nom,c in(('avant',milieu()),('apres',avec(L0))):
        bilan(nom,poses(c),contact=.48)
        el=[]
        for i in range(0,58,3):
            p=fkea(c.pose(i/60)); el.append(round(deg((-p['LUA'].col[1].xyz).angle(-p['LLA'].col[1].xyz))))
        print('  coude',el)
        TT=[0,.12,.20,.31,.38,.44,.48,.58,.66,.76,.9]; planche([fkea(c.pose(t)) for t in TT],'/tmp/est_%s.png'%nom,['%.2f'%t for t in TT],px=190)
