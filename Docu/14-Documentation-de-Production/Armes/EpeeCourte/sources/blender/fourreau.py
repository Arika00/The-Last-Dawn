# X : dégainer / rengainer l'épée courte. Buste, tête et bras gauche (main au fourreau) = capture du jeu ; bras droit redessiné :
# la lame SORT dans l'axe du fourreau, puis passe devant le corps, sans jamais traverser la hanche ni le torse. Rengainer = le même geste à l'envers.
from ea_clip import *
src=[l for l in open('fourreau_capture.txt').read().splitlines() if '|' in l and ';' in l and l[0].isdigit()]
KG=17; N=len(src); DT=1.25/(N-1)
def capt(i):
    q=dict(zip(('Waist','Neck','RS','RE','RW','LS','LE','LW'),[[float(x) for x in s.split(',')] for s in src[i].split('|')[1].split(';')])); o={j:Matrix.Identity(4) for j in JN}
    for k,(a,b,c) in q.items(): o[k]=Ry(rad(b))@Rx(rad(a))@Rz(rad(c))
    return o
CAP=[capt(i) for i in range(N)]
def lame(o): E=fkea(o)['epee']; return (E@GI@T(0,.1875,0)).translation,E.col[1].xyz.normalized()
pS,dS=lame(CAP[KG]); pF,dF=lame(CAP[-1])
if __name__=='__main__': print('fourreau',pS,dS,'fin',pF,dF)
SORTI=1.4; pO=pS-dS*SORTI+Vector((.18,-.05,.22))
tS=KG*DT; T_=lambda k:k*DT
W=[(KG,pS,dS),(KG+2,pS-dS*.45,dS),(KG+6,pO,dS),(KG+10,Vector((.08,.72,-1.42)),Vector((-.80,-.42,-.42))),(KG+14,Vector((.60,.38,-1.42)),Vector((-.55,.10,-.84))),(KG+19,Vector((1.02,.08,-1.25)),Vector((.05,.40,-.92))),(N-1,pF,dF)]
f=[piste([(k*DT,p[a]) for k,p,_ in W]) for a in range(3)]; g=[piste([(k*DT,d[a]) for k,_,d in W]) for a in range(3)]
gd=(bras_garde(CAP[KG]),bras_garde(CAP[-1]))
def cle(i):
    t=i*DT; v=lire_garde(CAP[i]); u=(i-KG)/(N-1-KG); w0=1-sm((i-KG)/14); w1=sm((i-KG-12)/(N-1-KG-12))
    v['px'],v['py'],v['pz']=[float(h(t)) for h in f]; d=Vector([float(h(t)) for h in g]).normalized(); v['th']=deg(math.asin(max(-1,min(1,d.y)))); v['psi']=deg(math.atan2(-d.x,-d.z)); v['cr']=.25*math.sin(math.pi*u)
    return pose_de(v,gd,w0,w1),w0,w1
d0={j:cle(KG)[0][j].inverted()@CAP[KG][j] for j in('RS','RE','RW')}; d1={j:cle(N-1)[0][j].inverted()@CAP[-1][j] for j in d0}
K=[]
for i in range(N):
    o=dict(CAP[i])
    if i>KG:
        q,w0,w1=cle(i); I=Matrix.Identity(4)
        for j in d0: o[j]=q[j]@lerpj(I,d0[j],w0)@lerpj(I,d1[j],w1)
    K.append(o)
if __name__=='__main__':
    for nom,P in (('capture',CAP[KG:]),('neuf',K[KG:])):
        c=Clip.__new__(Clip); c.nom,c.dur,c.N=nom,(N-1-KG)*DT,N-KG; c.d0={j:Matrix.Identity(4) for j in JN}; c.poses=lambda P=P:P; Clip.bilan(c)
        for i in range(0,len(P),2):
            p=fkea(P[i]); m=max((max(dedans(p[k],BOX[k],p['epee']@Vector((0,y,0))) for y in np.linspace(.45,2.55,14)),k) for k in('Head','UT','LT','LUL','LLL','LUA','LLA','LH')); print(nom,i+KG,'%.2f %s'%m,end=' ; ')
        print()
    from ea_rendu import planche
    ts=[KG,KG+3,KG+6,KG+8,KG+10,KG+12,KG+14,KG+17,KG+21,N-1]; planche([fkea(K[i]) for i in ts],'/home/claude/ea/x.png',['%d'%i for i in ts],px=170)
    print('\n'.join('{%s},'%','.join('%.1f'%deg(x) for j in('RS','RE','RW') for x in (lambda e:(e.x,e.y,e.z))(K[i][j].to_euler('ZXY'))) for i in range(KG+1,N)))
