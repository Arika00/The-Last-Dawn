
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, Euler
R=math.radians
def mat(nom):
    m=bpy.data.materials.get("SYM_"+nom)
    if not m: m=bpy.data.materials.new("SYM_"+nom)
    return m
def obj(nom,verts,faces,m,bevel=0.0,seg=1,smooth=False,ang=35):
    me=bpy.data.meshes.new(nom); me.from_pydata([tuple(v) for v in verts],[],faces); me.validate()
    bm=bmesh.new(); bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new(nom,me); bpy.context.scene.collection.objects.link(o)
    me.materials.append(mat(m))
    if bevel>0:
        b=o.modifiers.new("b","BEVEL"); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=R(ang)
        dg=bpy.context.evaluated_depsgraph_get(); n=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=n
    for p in o.data.polygons: p.use_smooth=smooth
    return o
def loft(nom,rings,m,cap=True,**k):
    """rings : listes de points 3D de meme longueur"""
    n=len(rings[0]); V=[p for r in rings for p in r]; F=[]
    for i in range(len(rings)-1):
        for j in range(n):
            a=i*n+j; b=i*n+(j+1)%n; F.append((a,b,b+n,a+n))
    if cap: F.append(tuple(range(n))[::-1]); F.append(tuple(range((len(rings)-1)*n,len(rings)*n)))
    return obj(nom,V,F,m,**k)
def plaque(nom,pts,ep,m,y=0,**k):
    """contour XZ extrude en Y"""
    n=len(pts); V=[(x,y-ep/2,z) for x,z in pts]+[(x,y+ep/2,z) for x,z in pts]
    F=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    return obj(nom,V,F,m,**k)
def tour(nom,prof,m,n=16,axe='Z',sx=1,sy=1,**k):
    rings=[[(r*math.cos(2*math.pi*j/n)*sx,r*math.sin(2*math.pi*j/n)*sy,z) for j in range(n)] for r,z in prof]
    o=loft(nom,rings,m,**k)
    if axe=='Y': o.data.transform(Matrix.Rotation(R(90),4,'X'))
    return o
def place(o,loc=(0,0,0),rot=(0,0,0),s=1):
    s=(s,s,s) if isinstance(s,(int,float)) else s
    o.data.transform(Matrix.Translation(loc)@Euler([R(a) for a in rot]).to_matrix().to_4x4()@Matrix.Diagonal((*s,1))); 
    if s[0]*s[1]*s[2]<0: o.data.flip_normals()
    return o
def joindre(nom,l):
    bpy.ops.object.select_all(action='DESELECT')
    for o in l: o.select_set(True)
    bpy.context.view_layer.objects.active=l[0]
    if len(l)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active; o.name=nom; o.data.name=nom
    return o
def lentille(x0,x1,hw,ep,m,nom,z0=0,z1=1,courbe=0,n=7,pointe=.62,base=.35):
    """feuille / plume : le long de Z, arete mediane"""
    rings=[]
    for i in range(n+1):
        t=i/n
        w=hw*(base+(1-base)*math.sin(min(t/pointe,1)*math.pi/2)) if t<pointe else hw*math.cos((t-pointe)/(1-pointe)*math.pi/2)
        w=max(w,.004); c=courbe*t*t; z=z0+(z1-z0)*t
        rings.append([(c-w,0,z),(c,-ep,z),(c+w,0,z),(c,ep,z)])
    return loft(nom,rings,m,bevel=.004)
# ------------------------------------------------------------------ epee
def epee(lame="acier",garde="fer",casse=False,L=1.42):
    P=[]; hw,ep=.155,.05
    def s(z,w,e): return [(-w,0,z),(-w*.38,-e,z),(w*.38,-e,z),(w,0,z),(w*.38,e,z),(-w*.38,e,z)]
    if not casse:
        P.append(loft("lame",[s(0,hw,ep),s(L*.8,hw*.8,ep*.85),s(L*.93,hw*.5,ep*.6),s(L,.006,.006)],lame,bevel=.006))
    else:
        b=s(.62,hw*.93,ep); dz=[.20,-.04,.10,-.08,.10,-.04]
        haut=[(x,y,z+d) for (x,y,z),d in zip(b,dz)]
        P.append(loft("lame",[s(0,hw,ep),s(.42,hw*.96,ep),haut],lame,bevel=.004))
        b2=s(.0,hw*.92,ep); bas=[(x,y,z+d*.9) for (x,y,z),d in zip(b2,dz)]
        f=loft("eclat",[bas,s(.30,hw*.8,ep*.85),s(.46,hw*.5,ep*.6),s(.56,.006,.006)],lame,bevel=.004)
        P.append(place(f,(.17,0,.90),(0,24,0)))
        e=loft("miette",[s(0,.03,.02),s(.09,.045,.025),s(.15,.006,.006)],lame,bevel=.003); P.append(place(e,(-.22,.0,.86),(0,-40,0)))
    g=[]
    for x,h,e in [(-.47,.095,.07),(-.38,.06,.06),(0,.078,.08),(.38,.06,.06),(.47,.095,.07)]:
        zc=.05*(abs(x)/.44)**2
        g.append([(x,-e,zc-h),(x,-e,zc+h),(x,e,zc+h),(x,e,zc-h)])
    P.append(loft("garde",g,garde,bevel=.014))
    prof=[]; 
    for i in range(7):
        z=-.06-i*.06; prof+= [(.062,z),(.05,z-.03)]
    P.append(tour("poignee",[(a*1.25,b) for a,b in prof],"cuir",n=10))
    P.append(place(tour("pommeau",[(.08,-.085),(.13,-.07),(.14,0),(.13,.07),(.08,.085)],garde,n=14,axe='Y',bevel=.006),(0,0,-.565)))
    return P
# ------------------------------------------------------------------ aile (vers +X)
def aile(m,n=6,taille=1.0,a0=8,a1=82):
    """aile dressee : bras courbe, grandes plumes larges qui se chevauchent, longues en haut, puis deux rangs de couvertures"""
    P=[]
    def rang(nb,L0,L1,w,y,dec):
        for i in range(nb):
            t=i/(nb-1); L=taille*(L0+(L1-L0)*t**.8)
            o=lentille(0,0,w*taille,.03,m,"plume",0,L,courbe=.16*taille*(1-.4*t),pointe=.72,base=.75,n=6)
            b=(.05+.20*t)*taille,(.02+.30*t)*taille
            P.append(place(o,(b[0],y-.010*i,b[1]),(0,90-(a0+dec+(a1-a0-dec)*t),0)))
    rang(n,.52,.98,.125,.04,0); rang(n-1,.36,.62,.115,-.035,5); rang(n-2,.20,.34,.105,-.10,10)
    bras=[]
    for k in range(7):
        t=k/6; x,z=(-.02+.30*t)*taille,(-.05+.44*t+.05*math.sin(t*math.pi))*taille; e=.075*taille*(1-.45*t)
        bras.append([(x-e,-.12,z),(x,-.12-e,z),(x+e,-.12,z),(x,-.05,z)])
    P.append(loft("bras",bras,m,bevel=.01))
    return P
def miroir(l):
    for o in l: place(o,s=(-1,1,1))
    return l

# ------------------------------------------------------------------ les 11 symboles
def ecu(e,k=1.0,n=9):
    """contour d'un ecu, moitie droite puis gauche"""
    d=[(0,.80),(.40,.76),(.66,.82)]
    for i in range(n+1):
        t=i/n; d.append((.66*math.cos(t*math.pi/2)**.75 if t<1 else 0,.45-1.40*t**1.0*(.55+.45*t)))
    g=[(-x,z) for x,z in d[1:-1]][::-1]
    c=[(x*k,(z+.05)*k-.05) for x,z in d+g]
    return c
def bombe(nom,cont,ep,h,m,y=0,**k):
    """plaque dont la face avant est bombee (sommet central)"""
    n=len(cont); cx,cz=0,.05
    r=[[(x,y+ep/2,z) for x,z in cont],[(x,y-ep/2,z) for x,z in cont]]
    for t in (.6,.25): r.append([(cx+(x-cx)*t,y-ep/2-h*(1-t*t),cz+(z-cz)*t) for x,z in cont])
    return loft(nom,r,m,**k)
def casque(m="acier",f="laiton"):
    P=[]
    def an(z,rx,ry,c=.72):
        o=[]
        for j in range(20):
            a=2*math.pi*j/20; ca,sa=math.cos(a),math.sin(a)
            y=ry*math.copysign(abs(sa)**c,sa); x=rx*math.copysign(abs(ca)**c,ca)
            av=max(0,-sa)**3*.10 # arete avant
            o.append((x,y-av,z))
        return o
    P.append(loft("heaume",[an(-.78,.50,.44),an(-.70,.52,.46),an(-.1,.56,.50),an(.28,.55,.49),an(.52,.47,.42),an(.66,.32,.28),an(.71,.12,.10)],m,bevel=.012,ang=28))
    P.append(loft("bord",[an(-.86,.54,.48),an(-.86,.57,.51),an(-.74,.57,.51),an(-.74,.52,.46)],f,bevel=.008))
    P.append(loft("bandeau",[an(.24,.55,.49),an(.24,.59,.53),an(.34,.585,.525),an(.34,.54,.48)],f,bevel=.008))
    # nasal en croix
    P.append(loft("nasal",[[(-w,-.60-y,z),(w,-.60-y,z),(w,-.40,z),(-w,-.40,z)] for z,w,y in [(-.76,.05,.0),(-.1,.06,.05),(.26,.075,.05)]],f,bevel=.012))
    for sg in (-1,1):
        # fentes des yeux, inclinees
        o=plaque("oeil",[(.10,-.045),(.44,-.01),(.44,.075),(.10,.05)],.16,"noir",y=0,bevel=.01)
        P.append(place(o,(0,-.50,.09),(0,0,0),(sg,1,1)))
        o=plaque("sourcil",[(.05,.055),(.50,.09),(.50,.145),(.05,.125)],.10,f,y=0,bevel=.012)
        P.append(place(o,(0,-.545,.09),(0,0,0),(sg,1,1)))
        for i in range(3):
            for j in range(2):
                o=tour("trou",[(.032,-.05),(.032,.05)],"noir",n=8,axe='Y'); P.append(place(o,(sg*(.17+.12*j),-.50+.035*j,-.28-.14*i)))
    return P
def couronne(m,f,n=7,h=.62,r=.62,hb=.34,gem=None):
    P=[]; N=n*4
    def c(k,z): return [(r*k*math.cos(2*math.pi*j/N),r*k*math.sin(2*math.pi*j/N),z) for j in range(N)]
    for z0,z1,e in [(0,.07,1.07),(hb-.05,hb+.02,1.06)]:
        P.append(loft("jonc",[c(.98,z0),c(e,z0),c(e,z1),c(.98,z1)],f,cap=False,bevel=.008))
    # bandeau + pointes d'un seul tenant (interieur / exterieur)
    hh=[h if j%4==2 else (hb+.10 if j%4 in(1,3) else hb+.02) for j in range(N)]
    V=[];F=[]
    for j in range(N):
        a=2*math.pi*j/N-math.pi/2+(-math.pi*2/N*2)
        for k,z in((1.0,0.02),(1.0+.10*(hh[j]/h),hh[j]),(.93+.10*(hh[j]/h),hh[j]),(.93,0.02)): V.append((r*k*math.cos(a),r*k*math.sin(a),z))
    for j in range(N):
        b=((j+1)%N)*4;a=j*4
        for q in range(4): F.append((a+q,b+q,b+(q+1)%4,a+(q+1)%4))
    P.append(obj("cercle",V,F,m,bevel=.01,ang=40))
    for i in range(n):
        a=2*math.pi*i/n-math.pi/2
        d=Vector((math.cos(a),math.sin(a),0))
        b=tour("boule",[(.005,-.06),(.045,-.04),(.06,0),(.045,.04),(.005,.06)],f,n=8); P.append(place(b,d*r*1.10+Vector((0,0,h+.04))))
        b=tour("cabochon",[(.075,0),(.06,.03),(.02,.05)],gem or f,n=8)
        P.append(place(b,d*r*1.0+Vector((0,0,.185)),(90,0,math.degrees(a)+90)))
    return P
def s1(): return epee("rouille","rouille",casse=True)
def s2(): return  epee("fer","fer")
def s3():
    A=[place(o,(0,-.05,-.42),(0,38,0)) for o in epee("fer","bronze",L=1.55)]
    B=[place(o,(0,.05,-.42),(0,-38,0)) for o in epee("fer","bronze",L=1.55)]
    return A+B
def s4():
    P=[bombe("champ",ecu(0),.10,.13,"acier",bevel=.006)]
    a,b=ecu(0,1.09),ecu(0,.93); n=len(a)
    P.append(loft("orle",[[(x,.07,z) for x,z in a],[(x,-.10,z) for x,z in a],[(x,-.13,z) for x,z in b],[(x,-.02,z) for x,z in b]],"bronze",cap=False,bevel=.012,ang=30))
    P.append(place(loft("arete",[[(-w,-.13-y,z),(0,-.19-y,z),(w,-.13-y,z),(0,.0,z)] for z,w,y in [(-.86,.03,-.10),(-.4,.06,.0),(.05,.075,.05),(.45,.06,.0),(.74,.05,-.08)]],"bronze",bevel=.008)))
    P.append(loft("fasce",[[(x,-.10-y,.16+w),(x,-.17-y,.16),(x,-.10-y,.16-w),(x,0,.16)] for x,w,y in [(-.63,.05,-.06),(-.3,.06,.02),(0,.075,.05),(.3,.06,.02),(.63,.05,-.06)]],"bronze",bevel=.008))
    P.append(place(tour("umbo",[(.20,0),(.19,.05),(.14,.11),(.05,.15)],"acier",n=16,bevel=.006),(0,-.14,.16),(90,0,0)))
    for x,z in [(.52,.66),(-.52,.66),(.53,.0),(-.53,.0),(.33,-.52),(-.33,-.52)]:
        P.append(place(tour("rivet",[(.045,0),(.035,.03),(.01,.045)],"bronze",n=8),(x,-.07,z),(90,0,0)))
    return P
def s5(): return casque("acier","bronze")
def s6():
    P=casque("acier","argent")
    for sg in (1,-1):
        A=[place(o,(.50,-.06,.02)) for o in aile("argent",6,1.0,6,84)]
        A.append(place(tour("attache",[(.15,0),(.15,.05),(.10,.09),(.03,.11)],"argent",n=12,bevel=.006),(.52,-.24,.02),(90,0,25)))
        P+=A if sg==1 else miroir(A)
    return P
def s7():
    P=[]
    for sg in (1,-1):
        A=[];r=.74;pts=[]
        for i in range(17):
            a=R(-84+i*9.2); pts.append((r*math.cos(a),r*math.sin(a)))
        rg=[]
        for i,(x,z) in enumerate(pts):
            d=Vector((x,0,z)).normalized(); e=.032*(1-.5*i/16)
            rg.append([(x+d.x*e,0,z+d.z*e),(x,-e,z),(x-d.x*e,0,z-d.z*e),(x,e,z)])
        A.append(loft("rameau",rg,"bronze"))
        for i in range(8):
            a=-72+i*18.5; x,z=r*math.cos(R(a)),r*math.sin(R(a)); L=.40-.012*i
            for cote,y in ((38,-.03),(-38,.03)):
                f=lentille(0,0,.098,.035,"or_vieux","feuille",0,L,pointe=.45,base=.12)
                # tangente vers le haut : angle a+90 dans le plan XZ
                A.append(place(f,(x,y,z),(cote*.35,90-(a+90+cote),0)))
            if i%2==1:
                b=tour("baie",[(.005,-.045),(.035,-.03),(.045,0),(.035,.03),(.005,.045)],"bronze",n=8); A.append(place(b,(x*1.0,-.08,z*1.0)))
        t=lentille(0,0,.098,.035,"or_vieux","feuille",0,.34,pointe=.45,base=.12)
        a=66; A.append(place(t,(r*math.cos(R(a)),0,r*math.sin(R(a))),(0,90-(a+84),0)))
        P+=A if sg==1 else miroir(A)
    P.append(plaque("lien",[(-.12,-.86),(.12,-.86),(.10,-.62),(-.10,-.62)],.16,"cuir",bevel=.02))
    return P
def s8(): return [place(o,(0,0,-.35),(14,0,0),1.25) for o in couronne("fer_noir","fer",7,.70)]
def s9():
    P=[place(o,(0,0,-.50),(12,0,0),1.12) for o in couronne("or","or",7,.74,r=.54,gem="grenat")]
    for sg in (1,-1):
        A=[place(o,(.50,-.12,-.30)) for o in aile("or_vieux",6,.95,6,84)]
        P+=A if sg==1 else miroir(A)
    return P
def rayon(L,w,m,onde=0,n=8,ep=.05):
    rg=[]
    for i in range(n+1):
        t=i/n; ww=max(w*(1-t)**.8,.004); c=onde*math.sin(t*math.pi*2)*(1-.3*t); e=max(ep*(1-t),.004)
        rg.append([(c-ww,0,t*L),(c,-e,t*L),(c+ww,0,t*L),(c,e,t*L)])
    return loft("rayon",rg,m,bevel=.004)
def s10():
    P=[place(tour("disque",[(.50,-.07),(.50,.05),(.44,.10),(.40,.07),(.33,.09),(.18,.155),(.05,.18)],"or",n=28,bevel=.006),(0,0,0),(90,0,0))]
    for i in range(12):
        a=i*30
        P.append(place(rayon(.24 and .56,.115,"or") if i%2==0 else rayon(.44,.075,"or_vieux",.05),(.47*math.sin(R(a)),0,.47*math.cos(R(a))),(0,a,0)))
    for i in range(24):
        a=i*15+7.5; P.append(place(tour("perle",[(.028,0),(.022,.02),(.006,.03)],"or_vieux",n=6),(.42*math.sin(R(a)),-.075,.42*math.cos(R(a))),(90,0,0)))
    return P
def s11():
    random.seed(7)
    d=[place(tour("astre",[(.10,.17),(.30,.145),(.47,.07),(.53,0),(.47,-.07),(.30,-.145),(.10,-.17)],"obsidienne",n=28,bevel=.004),(0,0,0),(90,0,0))]
    c=[place(tour("anneau",[(.52,-.03),(.60,-.012),(.60,.012),(.52,.03)],"braise",n=32),(0,0,0),(90,0,0))]
    for i in range(20):
        a=i*18+random.uniform(-3,3); L=[.44,.20,.30,.18][i%4]*random.uniform(.9,1.12)
        c.append(place(rayon(L,.075 if i%4==0 else .055,"braise",random.choice((-.035,.035)),ep=.035),(.56*math.sin(R(a)),0,.56*math.cos(R(a))),(0,a,0)))
    f=[]
    for i in range(7):
        a=R(i*360/7+random.uniform(-8,8)); k=random.uniform(.8,1.35)
        e=loft("eclat",[[(0,0,-.12),]*5,[(.05*math.cos(2*math.pi*j/5),.04*math.sin(2*math.pi*j/5),-.02+.02*(j%2)) for j in range(5)],[(0.01,0,.13)]*5],"obsidienne",cap=False,bevel=.003)
        f.append(place(e,(1.06*math.sin(a),random.uniform(-.1,.1),1.06*math.cos(a)),(random.uniform(-40,40),random.uniform(0,180),0),k))
    return {"Eclipse_Astre":d,"Eclipse_Couronne":c,"Eclipse_Fragments":f}
LISTE=[("01_LameBrisee",s1),("02_EpeeSimple",s2),("03_EpeesCroisees",s3),("04_Bouclier",s4),("05_Casque",s5),("06_CasqueAile",s6),
 ("07_CouronneLauriers",s7),("08_CouronneFer",s8),("09_CouronneAilee",s9),("10_SoleilDivin",s10),("11_Eclipse",s11)]

def piece():
    """piece d'argent : tranche epaisse, listel perle, epee en relief, meme dessin des deux cotes"""
    P=[place(tour("flan",[(.02,-.075),(.80,-.075),(.84,-.11),(.95,-.11),(.98,-.06),(.98,.06),(.95,.11),(.84,.11),(.80,.075),(.02,.075)],"argent",n=36,bevel=.008,ang=25),(0,0,0),(90,0,0))]
    for i in range(26):
        a=i*360/26
        for sg in (-1,1): P.append(place(tour("perle",[(.036,0),(.028,.022),(.008,.034)],"argent",n=6),(.735*math.sin(R(a)),sg*.074,.735*math.cos(R(a))),(-sg*90,0,0)))
    for sg in (-1,1):
        for o in epee("argent","argent",L=1.0):
            o.data.materials.clear(); o.data.materials.append(mat("argent")); P.append(place(o,(0,sg*.055,-.13),(0,0,0),(.88,.8,.80)))
    return P
LISTE.append(("Piece_Argent",piece))
