# Bras des passages, refaits à partir des vraies poses du jeu (fin du coup A, armement du coup B) :
#  - l'épée suit la courbe dessinée ; les mains gardent leur vraie prise, qui passe doucement de A à B ;
#  - le coude part de la direction qu'il a dans A et va à celle qu'il a dans B, sans jamais changer de côté d'un coup ;
#  - vrille naturelle : le pli du coude donne l'axe du bras, la rotation de la main est partagée entre avant-bras et poignet.
import sys
_a=sys.argv
from passages import *
sys.argv=_a
import scipy.ndimage as nd
P={
'DF':{'Root':(0.9367,0.0000,0.3502,0.0000,0.013,-0.450,-0.161),'Waist':(0.9823,-0.1820,0.0426,0.0079,0,0,0),'Neck':(0.9202,0.1091,-0.3644,-0.0925,0,0,0),'RS':(0.8786,0.2265,-0.3462,-0.2385,0,0,0),'RE':(0.8905,0.1914,0.0393,-0.4108,0,0,0),'RW':(0.6814,-0.6975,-0.2218,0.0024,0,0,0),'LS':(0.8425,0.3637,-0.3515,-0.1855,0,0,0),'LE':(0.6816,0.5527,0.1725,0.4473,0,0,0),'LW':(0.4454,-0.4712,0.5897,-0.4816,0,0,0),'SwordOffset':(1,0,0,0,0,0,0)},
'DA':{'Root':(0.9995,0.0000,-0.0304,0.0000,-0.035,-0.242,0.086),'Waist':(0.9132,0.0296,-0.4061,0.0132,0,0,0),'Neck':(0.9376,-0.0269,0.3465,-0.0126,0,0,0),'RS':(0.5013,0.7458,0.2416,0.3663,0,0,0),'RE':(0.2982,0.3864,-0.8098,-0.3256,0,0,0),'RW':(0.9262,-0.2189,0.1285,0.2788,0,0,0),'LS':(0.3848,0.8492,0.1822,0.3123,0,0,0),'LE':(0.2836,-0.5294,0.7979,-0.0522,0,0,0),'LW':(0.1102,-0.0063,-0.7808,-0.6150,0,0,0),'SwordOffset':(1,0,0,0,0,0,0)},
'GF':{'Root':(0.9994,0.0000,-0.0349,0.0000,0.092,-0.228,-0.111),'Waist':(0.9288,0.0324,-0.3690,0.0129,0,0,0),'Neck':(0.9479,-0.0288,0.3170,-0.0125,0,0,0),'RS':(0.5334,0.7044,0.1677,0.4373,0,0,0),'RE':(0.7797,0.5221,-0.2873,-0.1924,0,0,0),'RW':(0.9885,0.0000,0.0000,-0.1509,0,0,0),'LS':(0.1722,0.4628,-0.0953,-0.8643,0,0,0),'LE':(0.6822,0.5462,0.3794,0.3037,0,0,0),'LW':(0.9125,0.0000,0.0000,0.4092,0,0,0),'SwordOffset':(0.6389,-0.3031,-0.6389,0.3031,0.109,-0.108,0.000)},
'GA':{'Root':(0.9135,0.0000,0.4067,0.0000,-0.110,-0.530,0.160),'Waist':(0.9519,-0.1764,0.2462,0.0456,0,0,0),'Neck':(0.8076,0.0957,-0.5640,-0.1431,0,0,0),'RS':(0.6478,0.3564,0.6044,0.2967,0,0,0),'RE':(0.9249,0.3796,-0.0188,-0.0077,0,0,0),'RW':(0.9317,0.0000,0.0000,-0.3633,0,0,0),'LS':(0.3294,0.2104,-0.7537,-0.5284,0,0,0),'LE':(0.6157,0.4812,0.4916,0.3842,0,0,0),'LW':(0.9606,0.0000,0.0000,-0.2781,0,0,0),'SwordOffset':(0.6959,0.1254,-0.6959,-0.1254,0.109,-0.108,0.000)},
'HF':{'Root':(0.9962,-0.0841,0.0217,0.0018,0.000,-0.518,-0.233),'Waist':(0.9835,-0.1739,-0.0469,-0.0168,0,0,0),'Neck':(0.9831,0.1811,0.0264,0.0092,0,0,0),'RS':(0.8844,0.4658,0.0301,-0.0068,0,0,0),'RE':(0.7504,0.4148,-0.1119,-0.5023,0,0,0),'RW':(0.7410,-0.1960,-0.6139,0.1888,0,0,0),'LS':(0.9472,0.3174,0.0360,-0.0266,0,0,0),'LE':(0.5192,0.4748,0.0619,0.7080,0,0,0),'LW':(0.7614,-0.0991,0.6221,-0.1531,0,0,0),'SwordOffset':(0.7326,-0.2240,0.1879,0.6146,0,0,0)},
'HA':{'Root':(0.9760,0.0254,0.2162,-0.0056,0.000,-0.171,0.200),'Waist':(0.9959,0.0446,-0.0783,0.0076,0,0,0),'Neck':(0.9893,-0.0445,-0.1382,0.0134,0,0,0),'RS':(0.5334,0.7052,-0.0347,0.4659,0,0,0),'RE':(0.1496,0.4168,0.6710,0.5947,0,0,0),'RW':(0.2144,0.1799,0.9594,0.0347,0,0,0),'LS':(0.6537,0.7298,-0.0711,0.1873,0,0,0),'LE':(0.7490,-0.0847,0.5255,0.3946,0,0,0),'LW':(0.7283,-0.1812,-0.6369,0.1762,0,0,0),'SwordOffset':(0.9193,-0.2810,0.0806,0.2636,0,0,0)}}
def M4(v):
    q=Quaternion(v[:4]); q.normalize(); m=q.to_matrix().to_4x4(); m.translation=Vector(v[4:]); return m
POSE={k:{n:M4(v) for n,v in d.items()} for k,d in P.items()}
def buste(q): return T(*q['Root'].translation) @ (R3(q['Root']) @ q['Waist'])
def lerpM(a,b,w):
    m=a.to_quaternion().slerp(b.to_quaternion(),w).to_matrix().to_4x4() if a.to_quaternion().dot(b.to_quaternion())>=0 else a.to_quaternion().slerp(-b.to_quaternion(),w).to_matrix().to_4x4()
    m.translation=a.translation.lerp(b.translation,w); return m
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def base_(x,y): # colonnes x, y
    z=x.cross(y); m=Matrix.Identity(4)
    for i in range(3): m[i][0],m[i][1],m[i][2]=x[i],y[i],z[i]
    return m
def fkbras(q):
    B=buste(q); o={}
    for s,i in (('R',1),('L',-1)):
        sh=B@T(.8125*i,1.3125,0); A=R3(sh)@q[s+'S']; e=sh.translation-A.col[1].xyz*.9375; F=A@q[s+'E']; w=e-F.col[1].xyz
        H=F@q[s+'W']; H=T(*w)@H@T(0,-.1875,0); o[s]=dict(sh=sh.translation.copy(),e=e,w=w,H=H)
    o['E']=o['R']['H']@q['SwordOffset']@PRISE; o['B']=B; return o
FK={k:fkbras(q) for k,q in POSE.items()}
CENTRE=dict(R=-70,L=70); PART=.5
def vrille(M):
    q=M.to_quaternion(); return deg(2*math.atan2(q.y,q.w))
def bras(o,B,s,H,pole):
    """pole : direction du coude dans le repère du buste. Renvoie flexion, vrille totale de la main, pli du poignet"""
    i=1 if s=='R' else -1; sh=(B@T(.8125*i,1.3125,0)).translation; w=(H@T(0,.1875,0)).translation; v=w-sh; D=min(v.length,1.9365); u=v.normalized()
    p=R3(B)@pole; p=(p-u*p.dot(u)).normalized(); x=(.9375**2-1+D*D)/(2*D); e=u*x+p*math.sqrt(max(0,.9375**2-x*x)); f=(u*D-e).normalized(); a=e.normalized()
    n=a.cross(f)+p.cross(u)*.05; n=(n-a*n.dot(a)).normalized(); A=base_(n,-a); n2=(n-f*n.dot(f)).normalized(); F0=base_(n2,-f)
    t=vrille(F0.inverted()@R3(H)); c=CENTRE[s]; t=(t-c+180)%360-180+c; F=F0@Ry(rad(t*PART))
    o[s+'S'],o[s+'E'],o[s+'W']=R3(B).inverted()@A,A.inverted()@F,F.inverted()@R3(H)
    return deg(a.angle(f)),t,deg(math.acos(max(-1,min(1,(-f).dot(H.col[1].xyz.normalized())))))
def pole0(k,s):
    f=FK[k]; r=f[s]; u=(r['w']-r['sh']).normalized(); e=r['e']-r['sh']; e=e-u*e.dot(u); return (R3(f['B']).inverted()@e.normalized()).normalized()
NAT={'R':Vector((.74,-1,.45)).normalized(),'L':Vector((-.74,-1,.45)).normalized()}
def tourne(a,b,w):
    q=a.rotation_difference(b); ax,an=q.to_axis_angle(); return Matrix.Rotation(an*w,3,ax)@a
def prep(n):
    a,b=POSE[n[0]+'F'],POSE[n[1]+'A']; fa,fb=FK[n[0]+'F'],FK[n[1]+'A']; c=CL[n](); c.N=51
    for k,vs in AJ.get(n,{}).items(): c.p[k]=[(t,v) for (t,_),v in zip(c.p[k],vs)]; c.f[k]=piste(c.p[k])
    def ep(v): return epee(v['psi'],v['th'],v['ro'],(v['px'],v['py'],v['pz']))
    dA=ep(c.v(0)).inverted()@fa['E']; dB=ep(c.v(1)).inverted()@fb['E']; I=Matrix.Identity(4)
    G={s:(fa['E'].inverted()@fa[s]['H'],fb['E'].inverted()@fb[s]['H']) for s in 'RL'}; pol={s:(pole0(n[0]+'F',s),pole0(n[1]+'A',s)) for s in 'RL'}
    return dict(n=n,a=a,b=b,c=c,ep=ep,dA=dA,dB=dB,G=G,pol=pol)
def corps(d,u):
    v=d['c'].v(u); ka,kb=1-sm(u/.3),sm((u-.6)/.4); o=pose_de(v); q={}
    for k in ('Root','Waist','Neck'):
        m=o[k]; 
        if ka>0: m=m@lerpM(Matrix.Identity(4),pose_de(d['c'].v(0))[k].inverted()@d['a'][k],ka)
        if kb>0: m=m@lerpM(Matrix.Identity(4),pose_de(d['c'].v(1))[k].inverted()@d['b'][k],kb)
        q[k]=m
    for k in ('RH','RK','RA','LH','LK','LA'): q[k]=o[k]
    E=d['ep'](v)
    if ka>0: E=E@lerpM(Matrix.Identity(4),d['dA'],ka)
    if kb>0: E=E@lerpM(Matrix.Identity(4),d['dB'],kb)
    q['E']=E; q['B']=buste(q); return q
def main2(G,a,b):
    c=G.translation; return Ry(rad(a))@T(*c)@Matrix.Rotation(rad(b),4,(R3(G)@Vector((1,0,0))).normalized())@T(*(-c))@G
# relevés refaits : la lame monte devant lui puis bascule par-dessus (plan vertical), au lieu de tourner derrière le dos, bras croisés
CL['DH'] = lambda: Clip('DH', 1, FIN['D'], arr('H', psi=-3, th=129, ro=90), psi=K((.3,46),(.6,14)), th=K((.2,-14),(.45,40),(.7,98),(.88,124)), ro=K((.5,118)), px=K((.25,-.74),(.5,-.28),(.75,.08)), py=K((.2,.06),(.45,.86),(.7,1.76),(.88,2.14)), pz=K((.25,-1.46),(.5,-1.48),(.75,-1.02)),
    by=K((.25,-.40),(.6,-.22),(.8,-.15)), bz=K((.45,.02),(.8,.18)), bc=K((.4,34),(.75,26)), cc=K((.25,38),(.5,26),(.75,18)), ca=K((.3,-14),(.65,2),(.85,8)), cb=K((.45,-3),(.75,-1)))
CL['DD'] = lambda: Clip('DD', 1, FIN['D'], arr('D', psi=45, th=133, ro=34), psi=K((.4,58),(.7,48)), th=K((.2,-12),(.45,46),(.7,106),(.88,130)), ro=K((.5,100)), px=K((.25,-.66),(.5,.02),(.75,.66)), py=K((.2,.04),(.45,.90),(.7,1.94),(.88,2.36)), pz=K((.25,-1.44),(.5,-1.46),(.75,-.86)),
    by=K((.25,-.38),(.5,-.20),(.72,-.18)), bz=K((.4,0),(.75,.12)), bc=K((.35,30),(.65,10),(.85,-1)), cc=K((.2,36),(.45,6),(.7,-32),(.86,-48)), ca=K((.3,-12),(.6,3),(.8,5)), cb=K((.4,-3),(.75,3)))
CL['GG'] = lambda: Clip('GG', 1, FIN['G'], ARME['G'], psi=K((.2,-70),(.42,-14),(.62,44),(.82,88)), th=K((.2,62),(.42,58),(.62,34),(.82,10)), ro=K((.2,156),(.42,145),(.62,148),(.82,144)), px=K((.2,.80),(.42,.26),(.62,-.52),(.82,-1.18)), py=K((.2,1.96),(.42,1.32),(.62,.48),(.82,-.38)), pz=K((.2,-1.06),(.42,-1.42),(.62,-1.34),(.82,-.68)),
    by=K((.3,-.18),(.55,-.28),(.8,-.54)), bz=K((.4,.0),(.75,.14)), bc=K((.3,4),(.55,24),(.8,46)), cc=K((.2,-38),(.42,-4),(.65,38),(.84,70)), ca=K((.35,2),(.6,-10),(.82,-20)), cb=K((.4,3),(.65,-3),(.85,-1)))
for _k in ('DH','DD','GG'): AJ.pop(_k,None)
DEMI=Ry(math.pi)   # l'épée est symétrique : un demi-tour sur elle-même ne se voit pas, il évite de faire tourner les mains sur la fusée
def tour(a,b): return abs((vrille(R3(b))-vrille(R3(a))+180)%360-180)
def resous(n,**k):
    L=[_resous(n,x,**k) for x in (False,True)]; return min(L,key=lambda d:d['cout'])
def _resous(n,demi,dur=.63,w=.012,nat=.35):
    d=prep(n); d['cout']=0; G=d['G']; c0=sum(tour(*G[s])**2 for s in 'RL'); G2={s:(G[s][0],DEMI.inverted()@G[s][1]) for s in 'RL'}; c1=sum(tour(*G2[s])**2 for s in 'RL')
    d['demi']=demi
    if d['demi']: d['G']=G=G2; d['dB']=d['dB']@DEMI
    d['cout']+=sum((tour(*G[s])/60)**2*4 for s in 'RL')+(deg(d['dB'].to_quaternion().angle)/40)**2*8
    # la courbe de roulis arrive au bon demi-tour
    N=51; Q=[corps(d,i/(N-1)) for i in range(N)]; ga=range(-60,61,12); gb=range(-24,25,8); gr=[(a,b) for a in ga for b in gb]; res={}
    d['off']={}
    for s in 'RL':
        cout=np.zeros((N,len(gr)))
        for i,q in enumerate(Q):
            u=i/(N-1); g=lerpM(G[s][0],G[s][1],sm(u)); p=pole(d,s,u,nat)
            for j,(a,b) in enumerate(gr):
                fl,t,pl=bras({},q['B'],s,q['E']@main2(g,a,b),p); cout[i,j]=max(0,pl-30)**2/300+max(0,abs(t-CENTRE[s])-80)**2/300+(a*a+b*b)*1e-4
        A=np.array(gr,float); D=((A[:,None]-A[None])**2).sum(-1)*w; i0=gr.index((0,0)); V=np.full(len(gr),1e9); V[i0]=0; back=[]
        for i in range(1,N): M=V[None]+D; j=M.argmin(1); back.append(j); V=M[np.arange(len(gr)),j]+cout[i]
        d['cout']+=V[i0]; k=i0; ch=[k]
        for j in back[::-1]: k=j[k]; ch.append(k)
        c=nd.gaussian_filter1d(A[ch[::-1]],3,axis=0,mode='nearest'); x=np.linspace(0,1,N); f=np.array([sm(min(v,1-v)/.16) for v in x]); d['off'][s]=c*f[:,None]
    out=[]; inf=[]
    for i,q in enumerate(Q):
        u=i/(N-1); o={k:q[k] for k in q if k not in('E','B')}; r=[]
        for s in 'RL':
            H=q['E']@main2(lerpM(G[s][0],G[s][1],sm(u)),*d['off'][s][i]); r.append(bras(o,q['B'],s,H,pole(d,s,u,nat)))
            if s=='R': o['SwordOffset']=H.inverted()@q['E']@PRISE.inverted()
        o['taux']={}; out.append(o); inf.append(r)
    d['poses'],d['inf']=out,inf; return d
def pole(d,s,u,nat):
    p=tourne(d['pol'][s][0],d['pol'][s][1],sm(u)); return (p+NAT[s]*nat*math.sin(math.pi*u)).normalized()
def bilan(d,dur=.63):
    O,I=d['poses'],d['inf']; dt=dur/(len(O)-1)*60; m=[]
    for s,k in (('R',0),('L',1)): m.append('%s pli max %.0f (bouts %.0f/%.0f) vrille %.0f..%.0f'%(s,max(x[k][2] for x in I),I[0][k][2],I[-1][k][2],min(x[k][1] for x in I),max(x[k][1] for x in I)))
    v={}
    for j in ('RS','RE','RW','LS','LE','LW'):
        a=[deg(O[i-1][j].to_quaternion().rotation_difference(O[i][j].to_quaternion()).angle) for i in range(1,len(O))]; a=[min(x,360-x)/dt for x in a]; v[j]=round(max(a),1)
    c={}
    for i,o in enumerate(O):
        for k,x in mesure(o)['cont'].items():
            if x>c.get(k,(0,))[0]: c[k]=(x,round(i/50,2))
    print(d['n'],'prises R%.0f L%.0f écart fin %.0f'%(tour(*d['G']['R']),tour(*d['G']['L']),deg(d['dB'].to_quaternion().angle)),'demi-tour' if d['demi'] else '',' | '.join(m),'vitesse max °/image(60)',v,'contacts',c)
if __name__=='__main__':
    for n in (sys.argv[1:] if len(sys.argv)>1 else CL): bilan(resous(n))
