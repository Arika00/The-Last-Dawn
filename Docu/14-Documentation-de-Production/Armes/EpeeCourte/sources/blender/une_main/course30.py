# Course à l'épée (02/01/2027) : bras de coureur sur les appuis et le buste de NOTRE course (CourseV4). Le bras de l'épée, plus lourd, balance moins ;
# la lame reste basse, devant la hanche droite, pointe vers l'avant ; le bras libre pompe. Phase 0 = pose du pied droit.
from cc import *
import sys,json
def lire():
    D={};c=None
    for l in open('course30.txt').read().split('\n'):
        if l.startswith('@'): c=D[l.split()[0][1:]]=[]; continue
        if c is None or ';' not in l: continue
        f=[[float(x) for x in p.split(',')] for p in l.split(';')]; o={j:eul(*[x/10 for x in f[i]]) for i,j in enumerate(JN)}; o['Root']=Matrix.Translation([x/1000 for x in f[15]])@o['Root']; c.append(o)
    return D
DC=lire(); UP,AV=.9375,1.0; N=32
def base(nom,ph):
    c=DC[nom]; x=(ph%1)*len(c); i=int(x); a=x-i; A,B=c[i%len(c)],c[(i+1)%len(c)]; return {j:A[j].lerp(B[j],a) for j in JN}
def S(t,d=0): return math.cos(2*math.pi*(t-d))
# balancement moyen, amplitude, retard ; coude moyen, amplitude ; écart ; rentré
P=dict(R=(-17,23,.27, 74,-5, 15,-2), L=(-10,37,.77, 92,9, 12,12), poign=36, deh=12, lag=.05, souffle=4)
def bras(cote,ph,p):
    m,a,d,c0,c1,o,r=p; s=S(ph,d); s2=math.cos(4*math.pi*(ph-d-.06))
    return m+a*s, c0+c1*S(ph,d+.04)+2.5*s2, o, r+(8*s if cote<0 else 0)
def membre(chest,cote,sw,co,ouv,ren):   # os du bras et de l'avant-bras, repère du buste
    s,o=rad(sw),rad(ouv); e=Vector((cote*math.sin(o),-math.cos(s)*math.cos(o),-math.sin(s)*math.cos(o)))
    w,r=rad(sw+co),rad(ren); f=Vector((-cote*math.sin(r),-math.cos(w)*math.cos(r),-math.sin(w)*math.cos(r))); return (chest.to_3x3()@e).normalized(),(chest.to_3x3()@f).normalized()
def os2(u,X): Y=-u.normalized(); X=(X-Y*X.dot(Y)).normalized(); Z=X.cross(Y); return Matrix(((X.x,Y.x,Z.x,0),(X.y,Y.y,Z.y,0),(X.z,Y.z,Z.z,0),(0,0,0,1)))
def image(ph,nom='course',P=P):
    o=base(nom,ph); ch=R3(o['Root'])@o['Waist']
    for s,c in(('R',1),('L',-1)):
        p=bras(c,ph,P[s]); e,f=membre(ch,c,*p); X=f.cross(e)*-1; X=(e.cross(f)).normalized()
        if X.x<0: X=-X
        A,F=os2(e,X),os2(f,X); o[s+'S']=ch.inverted()@A; o[s+'E']=A.inverted()@F
        if s=='L': o['LW']=eul(-6,0,4); continue
        # lame : perpendiculaire à l'avant-bras, couchée vers l'avant par le poignet, ouverte vers l'extérieur
        n=X.cross(f).normalized(); n=n if n.z<0 or n.y>0 else -n
        k=rad(P['poign']+P['souffle']*S(ph,P['R'][2]+.25+P['lag'])); d=n*math.cos(k)+f*math.sin(k); dh=rad(P['deh']); d=(d*math.cos(dh)+Vector((1,0,0))*math.sin(dh)).normalized()
        th=deg(math.asin(d.y)); psi=deg(math.atan2(-d.x,-d.z)); b=base_lame(dict(th=th,psi=psi)); nn=-(f-d*f.dot(d)); q=b.to_3x3().transposed()@nn; ro=deg(math.atan2(-q.z,q.x))
        H=b@Ry(rad(ro))@GI; o['RW']=F.inverted()@H; o['_th']=(round(th),round(psi),round(p[0]),round(p[1]))
    return o
def q16(M):
    q=M.to_quaternion(); return [q.x,q.y,q.z,q.w]
if __name__=='__main__':
    for nom in('course','sprint'):
        V=[image(i/N,nom) for i in range(N+1)]; print(nom,[v['_th'] for v in V[::4]]); bilan(nom,V,dt=1/54)
    ph=[i/8 for i in range(8)]; planche([fkea(image(x)) for x in ph],'z_c30.png',['%.2f'%x for x in ph],px=230)
