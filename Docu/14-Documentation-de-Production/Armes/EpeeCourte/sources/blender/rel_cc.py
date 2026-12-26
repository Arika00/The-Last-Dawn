# Gestes relatifs à la garde tenue (esquives, F, défense) : écarts ajoutés à la garde, pied gauche devant. Repris des courbes d'avant, appuis échangés.
from cc import *
import course as _c
def miroir(p):
    q={}
    for k,c in p.items():
        if k[0] in 'rl' and len(k)==2 and k[1] in 'xyzpl' and k not in('ro',):
            k2={'r':'l','l':'r'}[k[0]]+k[1]; c=[(t,-x) for t,x in c] if k[1] in 'xl' else c; q[k2]=c
        else: q[k]=c
    return q
class Rel:
    def __init__(s,nom,dur,**p): s.nom,s.dur,s.p=nom,dur,p; s.f={k:piste(c) for k,c in p.items()}
    def pose(s,t,g):
        v=dict(G[g])
        for k,f in s.f.items(): v[k]+=float(f(min(max(t,0),s.dur)))
        return pose(v)
    def bilan(s):
        for n in('DROITE','GAUCHE','HAUT'): bilan(s.nom+' '+n,[s.pose(i/60,n) for i in range(int(round(s.dur*60))+1)])
A=_c.R; R={}
for n in('EsqDroite','EsqGauche','Bloc','Touche','Ressaisir','Feinte'): R[n]=Rel(n,A[n].dur,**A[n].p)
for n in('EsqAvant','Recul','Parade','Ebranle'): R[n]=Rel(n,A[n].dur,**miroir(A[n].p))
_e=R['Ebranle'].p; R['Ebranle']=Rel('Ebranle',.85,**{**_e,'px':[(0,0),(.12,.22),(.24,.22),(.42,.10),(.85,0)],'pz':[(0,0),(.11,.72),(.26,.72),(.50,.12),(.85,0)],'py':[(0,0),(.12,.05),(.24,.04),(.42,-.22),(.58,-.24),(.85,0)],'cr':[(0,0),(.12,0),(.3,0),(.85,0)]})
P=miroir(A['Pied'].p)
P.update(bx=[(0,0),(.22,-.26),(.46,-.28),(.80,-.04),(1,0)],bc=[(0,0),(.12,-6),(.24,8),(.385,34),(.46,34),(.80,6),(1,0)],cc=[(0,0),(.24,-4),(.385,-8),(.46,-8),(.8,-2),(1,0)],rl=[(0,0),(.24,30),(.45,44),(.86,0),(1,0)],
    gx=[(0,0),(.20,.05),(.385,.10),(.48,.08),(.8,0),(1,0)],gy=[(0,0),(.20,.05),(.385,.10),(.48,.08),(.8,0),(1,0)],gz=[(0,0),(.20,-.05),(.385,.05),(.48,.05),(.8,0),(1,0)])
R['Pied']=Rel('Pied',1.0,**P)
E_=dict(A['Epaule'].p)
for k in list(E_):
    if k[0] in 'rl' and k!='ro': del E_[k]
E_.update(lz=[(0,0),(.07,0),(.14,.16),(.32,-.80),(.50,-.80),(.68,0),(.75,0)],ly=[(0,0),(.07,.02),(.18,.28),(.33,0),(.50,0),(.59,.12),(.68,0),(.75,0)],lp=[(0,0),(.10,-10),(.26,12),(.33,0),(.75,0)],
    rz=[(0,0),(.05,0),(.18,-.62),(.24,-.55),(.40,.30),(.52,.30),(.70,0),(.75,0)],ry=[(0,0),(.05,.02),(.11,.16),(.19,.03),(.40,.19),(.50,.17),(.60,.12),(.70,0),(.75,0)],rp=[(0,0),(.08,-14),(.18,-4),(.38,-32),(.50,-28),(.68,0),(.75,0)],rl=[(0,0),(.18,14),(.38,8),(.70,0),(.75,0)],
    bc=[(0,0),(.10,4),(.32,-18),(.42,-24),(.55,-14),(.75,0)],cc=[(0,0),(.10,4),(.32,-16),(.42,-19),(.55,-10),(.75,0)],
    gx=[(0,0),(.16,.04),(.38,.06),(.52,.04),(.75,0)],gy=[(0,0),(.16,-.10),(.38,-.18),(.52,-.10),(.75,0)],gz=[(0,0),(.16,.20),(.38,.34),(.52,.18),(.75,0)],px=[(0,0),(.12,.08),(.36,.20),(.50,.16),(.75,0)],pz=[(0,0),(.12,.04),(.36,-.14),(.50,-.12),(.75,0)])
R['Epaule']=Rel('Epaule',.75,**E_)
if __name__=='__main__':
    import sys
    noms=sys.argv[1:] or list(R); F=[];t=[]
    for n in noms:
        R[n].bilan()
        for x in {'Pied':(.14,.24,.33,.385,.6),'Epaule':(.1,.18,.28,.38,.5),'Ebranle':(.12,.32,.55),'Parade':(.09,.2)}.get(n,(.10,.24) if R[n].dur>=.5 else (.09,)): F.append(fkea(R[n].pose(x,'DROITE'))); t.append('%s %.2f'%(n[-9:],x))
    for i in range(0,len(F),14): planche(F[i:i+14],'/home/claude/ea/ccr%d.png'%(i//14),t[i:i+14],px=130)
