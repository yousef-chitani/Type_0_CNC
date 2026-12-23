"""Key board for the HMI console: one 4 x 5 MX switch board; three side by side make the 12 x 5 keyboard (23 Dec 2026).
Writes Gerber + drill files (zip for JLCPCB) and a picture, then checks the board from the WRITTEN files:
clearances, edge distance, and that every net is joined and none touch. Run: python tools/pcb/keyboard_board.py
Circuit: column -> switch pin 1, switch pin 2 -> diode anode (A), diode cathode (stripe, K) -> row (QMK "COL2ROW").
Not made with KiCad: open the zip in JLCPCB's own viewer before ordering."""
import math, os, re, zipfile
from PIL import Image, ImageDraw
OUT=os.path.join(os.path.dirname(__file__),'..','..','cad','pcb','keyboard-4x5'); os.makedirs(OUT,exist_ok=True)
P=19.05; NX,NY=4,5; X0=Y0=9.275; BW=NX*P-.5; BH=NY*P-.5; TW=.4
pads=[]; npth=[]; tracks=[]; silk=[]      # pads: x,y,pad dia,hole dia,net  tracks: layer,x1,y1,x2,y2,w,net
def pad(x,y,d,h,n): pads.append((x,y,d,h,n))
def tr(l,n,*q): tracks.extend((l,*q[i],*q[i+1],TW,n) for i in range(len(q)-1))
GL={'C':[(1,1,0,1),(0,1,0,0),(0,0,1,0)],'R':[(0,0,0,1),(0,1,1,1),(1,1,1,.5),(1,.5,0,.5),(.4,.5,1,0)],'K':[(0,0,0,1),(0,.5,1,1),(0,.5,1,0)],
 '0':[(0,0,0,1),(0,1,1,1),(1,1,1,0),(1,0,0,0)],'1':[(.5,0,.5,1),(.5,1,.2,.8)],'2':[(0,1,1,1),(1,1,1,.5),(1,.5,0,.5),(0,.5,0,0),(0,0,1,0)],
 '3':[(0,1,1,1),(1,1,1,0),(0,.5,1,.5),(0,0,1,0)],'4':[(0,1,0,.5),(0,.5,1,.5),(1,1,1,0)],'5':[(1,1,0,1),(0,1,0,.5),(0,.5,1,.5),(1,.5,1,0),(1,0,0,0)],
 'T':[(0,1,1,1),(.5,0,.5,1)],'Y':[(0,1,.5,.5),(1,1,.5,.5),(.5,.5,.5,0)],'P':[(0,0,0,1),(0,1,1,1),(1,1,1,.5),(1,.5,0,.5)],'E':[(1,1,0,1),(0,1,0,0),(0,0,1,0),(0,.5,.8,.5)],
 'B':[(0,0,0,1),(0,1,1,1),(1,1,1,0),(1,0,0,0),(0,.5,1,.5)],'S':[(1,1,0,1),(0,1,0,.5),(0,.5,1,.5),(1,.5,1,0),(1,0,0,0)],' ':[]}
def text(s,x,y,h=1.2):
    for k,ch in enumerate(s): silk.extend((x+k*h*.95+a*h*.6,y+b*h,x+k*h*.95+c*h*.6,y+d*h,.15) for a,b,c,d in GL[ch])
for i in range(NX):
    cx=X0+i*P; tx=cx-3.1; top=Y0+(NY-1)*P+7.95
    tr('F','C%d'%(i+1),(tx,Y0+2.54),(tx,top)); pad(tx,top,1.6,.9,'C%d'%(i+1)); text('C%d'%(i+1),tx+1.3,top-.6)
    for j in range(NY):
        cy=Y0+j*P; c,r,m='C%d'%(i+1),'R%d'%(NY-j),'K%d_%d'%(i+1,NY-j)
        npth.append((cx,cy,4.0)); npth.extend([(cx-5.08,cy,1.75),(cx+5.08,cy,1.75)])
        pad(cx-3.81,cy+2.54,2.5,1.5,c); pad(cx+2.54,cy+5.08,2.5,1.5,m); pad(cx-1.7,cy-7.9,1.6,.8,r); pad(cx+5.92,cy-7.9,1.6,.8,m)
        tr('F',c,(cx-3.81,cy+2.54),(tx,cy+2.54)); tr('F',m,(cx+2.54,cy+5.08),(cx+6.6,cy+1.02),(cx+6.6,cy-7.22),(cx+5.92,cy-7.9))
        tr('B',r,(cx-1.7,cy-7.9),(cx-1.7,cy-6.3))
        b=[(-7,-7),(7,-7),(7,7),(-7,7),(-7,-7)]; silk.extend((cx+b[k][0],cy+b[k][1],cx+b[k+1][0],cy+b[k+1][1],.15) for k in range(4))
        silk.extend([(cx+.4,cy-8.85,cx+3.8,cy-8.85,.15),(cx+.4,cy-7.2,cx+3.8,cy-7.2,.15),(cx+.4,cy-8.85,cx+.4,cy-7.2,.15),(cx+3.8,cy-8.85,cx+3.8,cy-7.2,.15),(cx+.9,cy-8.85,cx+.9,cy-7.2,.3)])
for j in range(NY):
    y=Y0+j*P; n='R%d'%(NY-j); xl,xr=1.3,BW-1.3
    pad(xl,y-7.9,1.5,.9,n); pad(xr,y-7.9,1.5,.9,n); tr('B',n,(xl,y-7.9),(xl,y-6.3),(xr,y-6.3),(xr,y-7.9)); text('R%d'%(NY-j),2.5,y-8.5)
text('TYPE 0 KEYS',X0+P+1.75,Y0+4*P+7.75)
# ---- write
f6=lambda v:'%d'%round(v*1e6)
def gerber(name,fn,draws,flashes,neg=False):
    ap={}; body=[]
    for x1,y1,x2,y2,w in draws: body.append((w,'X%sY%sD02*\nX%sY%sD01*'%tuple(map(f6,(x1,y1,x2,y2)))))
    for x,y,d in flashes: body.append((d,'X%sY%sD03*'%(f6(x),f6(y))))
    for w,_ in body: ap.setdefault(round(w,3),10+len(ap))
    s='%%TF.FileFunction,%s*%%\n%%TF.FilePolarity,%s*%%\n%%FSLAX46Y46*%%\n%%MOMM*%%\n%%LPD*%%\nG01*\n'%(fn,'Negative' if neg else 'Positive')
    s+=''.join('%%ADD%dC,%.3f*%%\n'%(k,w) for w,k in ap.items())
    for w,k in ap.items(): s+='D%d*\n'%k+'\n'.join(b for q,b in body if round(q,3)==w)+'\n'
    open(os.path.join(OUT,name),'w',newline='\n').write(s+'M02*\n')
def drill(name,holes,kind):
    ds=sorted({h for _,_,h in holes}); s='M48\n; #@! TF.FileFunction,%s\nFMAT,2\nMETRIC,TZ\n'%kind+''.join('T%dC%.3f\n'%(k+1,d) for k,d in enumerate(ds))+'%\nG90\nG05\n'
    for k,d in enumerate(ds): s+='T%d\n'%(k+1)+''.join('X%.3fY%.3f\n'%(x,y) for x,y,h in holes if h==d)
    open(os.path.join(OUT,name),'w',newline='\n').write(s+'M30\n')
al=[(x,y,d) for x,y,d,h,n in pads]; mk=[(x,y,d+.1) for x,y,d in al]
edge=[(0,0,BW,0,.1),(BW,0,BW,BH,.1),(BW,BH,0,BH,.1),(0,BH,0,0,.1)]
N='type0-keys'; files={'.GTL':('Copper,L1,Top',[t[1:6] for t in tracks if t[0]=='F'],al),'.GBL':('Copper,L2,Bot',[t[1:6] for t in tracks if t[0]=='B'],al),
 '.GTS':('Soldermask,Top',[],mk),'.GBS':('Soldermask,Bot',[],mk),'.GTO':('Legend,Top',silk,[]),'.GKO':('Profile,NP',edge,[])}
for e,(fn,d,fl) in files.items(): gerber(N+e,fn,d,fl,'mask' in fn)
drill(N+'-PTH.DRL',[(x,y,h) for x,y,d,h,n in pads],'Plated,1,2,PTH'); drill(N+'-NPTH.DRL',npth,'NonPlated,1,2,NPTH')
with zipfile.ZipFile(os.path.join(OUT,N+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
    for f in [N+e for e in files]+[N+'-PTH.DRL',N+'-NPTH.DRL']: z.write(os.path.join(OUT,f),f)
# ---- read the written files back and check them
def rg(e):
    ap={}; cur=None; pos=None; seg=[]; fl=[]
    for l in open(os.path.join(OUT,N+e)):
        m=re.match(r'%ADD(\d+)C,([\d.]+)',l)
        if m: ap[m[1]]=float(m[2]); continue
        m=re.match(r'D(\d\d+)\*',l)
        if m: cur=ap[m[1]]; continue
        m=re.match(r'X(-?\d+)Y(-?\d+)D0([123])',l)
        if m:
            q=(int(m[1])/1e6,int(m[2])/1e6)
            if m[3]=='1': seg.append((*pos,*q,cur))
            if m[3]=='3': fl.append((*q,cur))
            pos=q
    return seg,fl
def rd(e):
    t={}; cur=None; o=[]
    for l in open(os.path.join(OUT,N+e)):
        m=re.match(r'T(\d+)C([\d.]+)',l); n=re.match(r'T(\d+)$',l.strip()); q=re.match(r'X([\d.]+)Y([\d.]+)',l)
        if m: t[m[1]]=float(m[2])
        elif n: cur=t[n[1]]
        elif q: o.append((float(q[1]),float(q[2]),cur))
    return o
def pd(p,s):
    x1,y1,x2,y2=s; dx,dy=x2-x1,y2-y1; L=dx*dx+dy*dy; t=0 if L==0 else max(0,min(1,((p[0]-x1)*dx+(p[1]-y1)*dy)/L)); return math.hypot(p[0]-x1-t*dx,p[1]-y1-t*dy)
def cross(a,b):
    o=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]); A,B,C,D=a[:2],a[2:],b[:2],b[2:]; return o(A,B,C)*o(A,B,D)<0 and o(C,D,A)*o(C,D,B)<0
def gap(a,b):       # shapes (x1,y1,x2,y2,w)
    s,t=a[:4],b[:4]; d=0 if cross(s,t) else min(pd(s[:2],t),pd(s[2:],t),pd(t[:2],s),pd(t[2:],s)); return d-(a[4]+b[4])/2
pth,nph=rd('-PTH.DRL'),rd('-NPTH.DRL'); sh=[]
for L in ('.GTL','.GBL'):
    seg,fl=rg(L); sh+=[(L,s) for s in seg]+[(L,(x,y,x,y,d)) for x,y,d in fl]
par=list(range(len(sh)))
def find(i):
    while par[i]!=i: par[i]=par[par[i]]; i=par[i]
    return i
for i in range(len(sh)):
    for j in range(i):
        if sh[i][0]==sh[j][0] and gap(sh[i][1],sh[j][1])<=-.05: par[find(i)]=find(j)
at={}
for i,(L,s) in enumerate(sh):       # plated holes join the two layers
    if s[0]==s[2] and s[1]==s[3]: at.setdefault((round(s[0],3),round(s[1],3)),[]).append(i)
for x,y,_ in pth: a=at[(round(x,3),round(y,3))]; assert len(a)==2; par[find(a[0])]=find(a[1])
minc=min((gap(sh[i][1],sh[j][1]),sh[i][1],sh[j][1]) for i in range(len(sh)) for j in range(i) if sh[i][0]==sh[j][0] and find(i)!=find(j))
grp={}; [grp.setdefault(find(at[(round(x,3),round(y,3))][0]),set()).add(n) for x,y,d,h,n in pads]
want={n for *_,n in pads}; ok=all(len(v)==1 for v in grp.values()) and len(grp)==len(want)
hole=min(gap((x,y,x,y,h),s) for x,y,h in nph for _,s in sh); ed=min(min(min(s[0],s[2]),min(s[1],s[3]),BW-max(s[0],s[2]),BH-max(s[1],s[3]))-s[4]/2 for _,s in sh)
ring=min((d-h)/2 for x,y,d,h,n in pads); allh=pth+nph; hh=min(math.hypot(a[0]-b[0],a[1]-b[1])-(a[2]+b[2])/2 for k,a in enumerate(allh) for b in allh[:k])
body=min(max(abs(x-(X0+i*P)),abs(y-(Y0+j*P)))-7-d/2 for x,y,d,h,n in pads if h<1.5 for i in range(NX) for j in range(NY))
print('board %.2f x %.2f mm, %d plated and %d plain holes, %d nets'%(BW,BH,len(pth),len(nph),len(want)))
print('nets joined and separate:',ok); print('closest copper of two nets %.2f mm | copper to plain hole %.2f | copper to edge %.2f | ring %.2f | hole to hole %.2f | solder pads outside switch bodies by %.2f'%(minc[0],hole,ed,ring,hh,body))
assert ok and minc[0]>=.2 and hole>=.2 and ed>=.3 and ring>=.25 and hh>=.5 and body>=0,'BOARD CHECK FAILED'
# ---- picture: front and back, drawn from the written files
k=12; W=Image.new('RGB',(int(2*BW*k+3*40),int(BH*k+80)),'white'); D=ImageDraw.Draw(W)
def view(ox,flip,layers):
    X=lambda x:ox+((BW-x) if flip else x)*k; Y=lambda y:40+(BH-y)*k
    D.rectangle((ox,40,ox+BW*k,40+BH*k),fill=(18,92,52))
    def ln(s,c): D.line((X(s[0]),Y(s[1]),X(s[2]),Y(s[3])),fill=c,width=max(1,round(s[4]*k))); [D.ellipse((X(x)-s[4]*k/2,Y(y)-s[4]*k/2,X(x)+s[4]*k/2,Y(y)+s[4]*k/2),fill=c) for x,y in (s[:2],s[2:4])]
    for e,c in layers: [ln(s,c) for s in rg(e)[0]]
    for x,y,d in al: ln((x,y,x,y,d),(214,176,80))
    for x,y,d in allh: ln((x,y,x,y,d),(255,255,255))
view(40,False,[('.GTL',(46,150,88)),('.GTO',(240,240,240))]); view(int(80+BW*k),True,[('.GBL',(46,150,88))])
W.save(os.path.join(OUT,'type0-keys.png'))
