from fluide import *
import cairocffi as ca, sys
def dessin(F,fn,cols=8,sc=62,yaw=180,pit=6,titre=""):
    import numpy as np
    n=len(F); rows=(n+cols-1)//cols; W,H=190,360; s=ca.ImageSurface(ca.FORMAT_RGB24,W*cols,H*rows); c=ca.Context(s); c.set_source_rgb(.93,.93,.91); c.paint(); M=rx(pit)@ry(yaw)
    col=lambda p:(.20,.18,.17) if p=="LT" else (.42,.45,.33) if p=="UT" else (.86,.70,.52) if p=="Head" else (.83,.58,.36) if p[0]=="R" else (.45,.58,.76)
    for i,ps in enumerate(F):
        ox,oy=W*(i%cols)+W/2,H*(i//cols)+140; P=fk(ps); L_=[]
        pr=lambda q:(lambda r:(ox+r[0]*sc,oy-r[1]*sc))(M@q)
        for p,(o,R) in P.items():
            if p=="HRP": continue
            h=np.array(SIZE[p])/2; fs=[]
            for ax in range(3):
                for g in(-1,1):
                    nn=np.zeros(3);nn[ax]=g; nw=M@(R@nn)
                    if nw[2]<=0: continue
                    a,b=[q for q in range(3) if q!=ax]; pts=[]
                    for u,v in((-1,-1),(1,-1),(1,1),(-1,1)): t=nn*h;t[a]=u*h[a];t[b]=v*h[b];pts.append(pr(o+R@t))
                    fs.append((pts,.5+.5*max(0,nw@np.array([.25,.6,.76]))))
            L_.append(((M@o)[2],p,fs))
        for _,p,fs in sorted(L_,key=lambda t:t[0]):
            for pts,k in fs:
                c.move_to(*pts[0]);[c.line_to(*q) for q in pts[1:]];c.close_path();c.set_source_rgb(*[x*k for x in col(p)]);c.fill_preserve();c.set_source_rgb(.1,.1,.1);c.set_line_width(.8);c.stroke()
        c.set_source_rgb(.1,.1,.1);c.set_font_size(13);c.move_to(ox-85,H*(i//cols)+16);c.show_text("%s %d"%(titre,i))
    s.write_to_png(fn)
if __name__=="__main__":
    for k in("course","sprint"): F=cycle_fluide(k)[0]; dessin(F[::12],k+"_face.png",titre=k)
    dessin(depart_fluide()[0][::14],"dep_face.png",titre="dep")
