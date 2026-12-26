# audit de posture : équilibre, appuis, genoux, dos, tête, coudes
from gestes_cc import *
M=dict(Head=.08,UT=.30,LT=.14,RUA=.035,RLA=.025,LUA=.035,LLA=.025,RUL=.10,LUL=.10,RLL=.05,LLL=.05,RF=.015,LF=.015)
CT=dict(DROITE=.46,GAUCHE=.47,HAUT=.46,ESTOC=.47,E=.75,IMPARABLE=.87)
def hull_dist(p,pts):   # distance signée du point au polygone d'appui (négatif : dedans)
    from scipy.spatial import ConvexHull
    H=ConvexHull(pts); return max(float(e[0]*p[0]+e[1]*p[1]+e[2]) for e in H.equations)
def etude(c,t):
    v=c.v(t); o=pose(v); p=fkea(o); com=sum((p[k].translation*m for k,m in M.items()),Vector())/sum(M.values()); pts=[]
    for k in('RF','LF'):
        for x in(-.27,.27):
            for z in(-.45,.45):
                q=p[k]@Vector((x,-.18,z)); 
                if q.y+3<.14: pts.append((q.x,q.z))
    try: d=hull_dist((com.x,com.z),pts) if len(pts)>=3 else 9
    except Exception: d=9
    fwd=lambda M_:Vector((-M_.col[2].x,-M_.col[2].y,-M_.col[2].z)); r={}
    r['equilibre']=round(d,2); r['appuis']=len(pts)
    for s in 'RL':
        a,b=-p[s+'UL'].col[1].xyz,-p[s+'LL'].col[1].xyz; r['genou'+s]=round(deg(a.angle(b)))
        kn=p[s+'LL']@Vector((0,.5625,0)); ft=p[s+'F'] if s+'F' in p else None; f=fwd(ft); f.y=0; hip=p[s+'UL']@Vector((0,.5625,0)); g=(kn-hip); g.y=0
        r['valgus'+s]=round(deg(f.angle(g))) if g.length>.25 and f.length>.1 else 0
    up=p['UT'].col[1].xyz; r['buste_av']=round(deg(math.atan2(-up.z,up.y))); r['buste_cote']=round(deg(math.atan2(up.x,up.y)))
    hz=lambda m:deg(math.atan2(-fwd(m).x,-fwd(m).z)); r['epaules']=round(hz(p['UT'])); r['hanches']=round(hz(p['LT'])); r['torsion']=round(wrap(r['epaules']-r['hanches']))
    h=fwd(p['Head']); r['regard_lacet']=round(deg(math.atan2(-h.x,-h.z))); r['regard_haut']=round(deg(math.asin(max(-1,min(1,h.y))))); r['cou']=round(ang(p['Head'],p['UT']))
    r['bassin_y']=round(p['LT'].translation.y+3,2)
    r['coudeD']=round(deg((-p['RUA'].col[1].xyz).angle(-p['RLA'].col[1].xyz))); r['coudeG']=round(deg((-p['LUA'].col[1].xyz).angle(-p['LLA'].col[1].xyz)))
    return r
if __name__=='__main__':
    for f,ts in((droite,(.28,.37,.46,.53,.62,.75)),(gauche,(.28,.37,.47,.53,.62,.75)),(haut,(.30,.37,.46,.53,.62,.75)),(imparable,(.40,.68,.78,.87,.95,1.05,1.20,1.32)),(technique,(.46,.66,.75,.82,.92)),(milieu,(.32,.47,.56))):
        c=f(); print('==',c.nom)
        R=[etude(c,t) for t in ts]; print('%-13s'%'t',*('%6.2f'%t for t in ts))
        for k in R[0]: print('%-13s'%k,*('%6s'%r[k] for r in R))
