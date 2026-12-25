import json,subprocess,sys,numpy as np,cairocffi as ca
from rig import SIZE,ry,rx
d=json.load(open("demo5.json")); W,H=1530,640
import glob
NR=len(glob.glob('ref/*.png'))
def quat(w,x,y,z): return np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])
Bi=np.array([[1,0,0],[0,0,1],[0,-1,0]],float)
def col(p):
    if p=="LT":return(.20,.18,.17)
    if p in("UT",):return(.42,.45,.33)
    if p=="Head":return(.86,.70,.52)
    return (.83,.58,.36) if p[0]=="R" else (.45,.58,.76)
def frame(i,txt):
    s=ca.ImageSurface(ca.FORMAT_RGB24,W,H); c=ca.Context(s); c.set_source_rgb(.93,.93,.91); c.paint(); z=d["z"][i]; row=d["k"][i]
    for cx,M in((255,rx(8)@ry(158)),(765,rx(4)@ry(-90)),(1275,rx(12)@ry(-10))):
        c.save(); c.rectangle(cx-255,0,510,H); c.clip(); sc=86; oy=275
        pr=lambda q:(lambda r:(cx+r[0]*sc,oy-r[1]*sc,r[2]))(M@q)
        c.set_line_width(1.2); c.set_source_rgb(.76,.76,.73)
        for k in range(-7,8):
            zz=-(np.floor(z/2)*2+k*2-z)
            a,b=pr(np.array([-4,-3,zz])),pr(np.array([4,-3,zz])); c.move_to(*a[:2]); c.line_to(*b[:2]); c.stroke()
        for x in range(-4,5,2):
            a,b=pr(np.array([x,-3,-14.])),pr(np.array([x,-3,14.])); c.move_to(*a[:2]); c.line_to(*b[:2]); c.stroke()
        F=[]
        for k,p in enumerate(d["parts"]):
            v=row[k*7:k*7+7]; pos=Bi@np.array([v[0],v[1]-z,v[2]]); R=Bi@quat(*v[3:]); h=np.array(SIZE[p])/2
            sh=[pr(np.array([(pos+R@(h*np.array(q)))[0],-3,(pos+R@(h*np.array(q)))[2]]))[:2] for q in((-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1))]
            c.set_source_rgba(0,0,0,.07); c.move_to(*sh[0]); [c.line_to(*q) for q in sh[1:]]; c.fill()
            faces=[]
            for ax in range(3):
                for g in(-1,1):
                    n=np.zeros(3);n[ax]=g;nw=M@(R@n)
                    if nw[2]<=0:continue
                    o=[q for q in range(3) if q!=ax]; P=[]
                    for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):
                        t=n*h;t[o[0]]=a*h[o[0]];t[o[1]]=b*h[o[1]];P.append(pr(pos+R@t))
                    faces.append((P,.5+.5*max(0,nw@np.array([.25,.6,.76])),(ax,g)))
            F.append(((M@pos)[2],p,faces))
        for _,p,faces in sorted(F,key=lambda t:t[0]):
            for P,k,_ in faces:
                c.move_to(*P[0][:2]); [c.line_to(*q[:2]) for q in P[1:]]; c.close_path(); c.set_source_rgb(*[u*k for u in col(p)]); c.fill_preserve(); c.set_source_rgba(.1,.1,.1,.55); c.set_line_width(1); c.stroke()
        c.restore()
    c.set_source_rgb(.15,.15,.15); c.select_font_face("sans"); c.set_font_size(26); c.set_font_size(24); c.move_to(16,34); c.show_text(txt); return bytes(s.get_data()),s

def name(i): return [n for n,f in d["marks"] if i>=f][-1]
if len(sys.argv)>1:
    for k in sys.argv[1:]: frame(int(k),name(int(k)))[1].write_to_png(f"s{k}.png")
    sys.exit()
N=len(d["k"]); M2=[f for _,f in d["marks"]]+[N]; seq=[]
a0,b0=M2[1],M2[3]
seq=[(i,name(i)) for i in range(b0)]+[(i,name(i)+"  (ralenti x3)") for a,b in((M2[0]+18,M2[1]+36),(M2[2]+40,M2[2]+76)) for i in range(a,b) for _ in range(3)]
ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r","60","-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-preset","veryfast","/mnt/user-data/outputs/Course_Face.mp4"],stdin=subprocess.PIPE)
C={}
for i,t in seq:
    if C.get("k")!=(i,t): C={"k":(i,t),"b":frame(i,t)[0]}
    ff.stdin.write(C["b"])
ff.stdin.close(); ff.wait()
