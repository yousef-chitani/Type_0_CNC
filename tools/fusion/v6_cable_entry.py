"""Cable routes (D-507, D-508, D-510): signal through one printed hood over the 65 mm hole at (530, 80); power apart from it, in at the rear; every long run in slotted trunking.
Run inside Fusion with Type_0_v6.1 open. WRITE = False only checks; True replaces this script's own components and cuts HOLES in the real parts (a hole already cut is left alone). Does not save.
Run with plain Python it checks only the paths: bends, cable to cable, power to signal, hood, holes, trunking.
Hood: one PETG print, on its left side (X up), no supports. Open to the front and the rear; a 10 high sill at each end keeps water on the bench out of the hole; slots for cable ties outside each sill.
Trunking: SES-Sterling GF-DIN-A7/5 from the maker's data sheet (GF-DINA.pdf, tlauk.net): real outside size with the lid on 23 x 23, 35.5 x 23, 48 x 23, 48 x 35.5 (H x W); the top 12 leans inward to the lid clip; slots 5 at 12.5, 7 or 9 above the base. Floor punching not drawn.
Cables enter and leave through the ends or the slotted sides: anything over 5 thick needs a finger broken out (opening 17.5), between 3 above the base and the lid's legs (7.6 deep).
Power: along the top of the backplate, back through the partition block, under the bench top, up behind the Y chain; the mains lead comes in through the rear bay panel. Y1, Y2: straight up from the cabinet into their own frame tubes.
Every cable ends in bare wires at the cabinet (StepperOnline drawings CE5-M5-20, CE2M, CM2M-20).
Cable diameters: spindle 9.5 from igus, mains flex 11.9 from TLC-Direct (E35); the others ASSUMED (makers do not state them). Ends inside the cabinet are approximate. Hoses are not drawn."""
import math
try: import adsk.core, adsk.fusion
except ImportError: adsk=None
WRITE=False; NAME='Cable entry hood (D-507)'; SIG='Signal cables (D-508)'; POW='Power cables (D-508)'; DUCT='Cable trunking (D-510)'; OLD=('Holes to drill (D-508)','Cable run sections (D-507)','Motor cable entry (D-500)')
HX,HY=530.,80.; X0,X1=484.,576.; W=3.5; ZT=74.; ZF=ZT+4; ZR=112.; SILL=84.; YS=(24.,136.); YE=(18.,142.); YT=(2.,158.); OPEN=68.; SW=4.
SCREWS=((490.,10.),(570.,10.),(490.,150.),(570.,150.)); TIES=[496.5+9.5*i for i in range(8)]; SWEEP=(405.,519.,-35.,672.,117.,327.)
LO=lambda d:SILL+d/2+1.3; HI=lambda d:ZR-W-d/2-1
HOLES=[('Bench top, power, behind the Y chain',35.,(489.,740.,38.),(489.,740.,74.)),('Partition block, power',35.,(473.5,135.,1.5),(473.5,173.,1.5)),('Rear bay panel, mains lead',20.,(565.,796.,100.),(565.,804.,100.))]+[(f'{a} tube, {k}: timber, base plate, tube floor',14.,(x,y,-51. if x>0 else 38.),(x,y,86.5)) for a,x in(('Y1',-360.),('Y2',360.)) for k,y in(('encoder',35.),('motor power',112.))]
# name, catalogue H and W, real outside box, long axis (0 X, 1 Y), side the base is on: axis and sign, 'S' or 'P'
DUCTS=[('Signal, front of cabinet',50,25,(-300.,455.,-54.,-31.,-99.,-51.),0,(2,1),'S'),('Power, top of backplate',50,25,(-285.,385.,78.,126.,-82.5,-59.5),0,(1,1),'P'),
('Power, under the bench top',50,37.5,(459.,494.5,180.,650.,-10.,38.),1,(2,1),'P'),('Mains, right edge of the bench',50,25,(579.,602.,170.,670.,74.,122.),1,(2,-1),'P'),('Signal, under the Y chain',37.5,25,(433.5,456.5,285.,690.,74.,109.5),1,(2,-1),'S')]
BLOCK=(0.,60.,-62.,-24.,-51.,38.); WALL=1.5; LEG=7.6; SIDE=3.   # 38 x 89 CLS offcut on the front apron: holds the front trunking between the joists
def planes(H,W):   # real inside of the trunking as half planes nx*s+ny*h<=c (s from the middle, h from the outside of the base), and its area; measured on the data sheet's to-scale section
    f,a=(1.5,1.42) if H<25 else (2.,1.85); k=H-12.05; P=[(W/2-a,f),(W/2-1.5,k),(W/2-1.5-(H-1.55-k)*5.3/9.35,H-1.55)]; o=[(0,-1,-f),(0,1,H-1.55)]
    for (x0,y0),(x1,y1) in zip(P,P[1:]): L=math.hypot(x1-x0,y1-y0); n,m=(y1-y0)/L,(x0-x1)/L; o+=[(n,m,n*x0+m*y0),(-n,m,n*x0+m*y0)]
    Q=P+[(-x,y) for x,y in reversed(P)]; return o,abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(Q,Q[1:]+Q[:1])))/2
def local(b,ax,ba,sg):   # box to (function point -> along, s, h), real H, real W
    sd=({0,1,2}-{ax,ba}).pop(); base=b[2*ba+1] if sg>0 else b[2*ba]; mid=(b[2*sd]+b[2*sd+1])/2; return (lambda p:(p[ax],p[sd]-mid,(base-p[ba])*sg)),b[2*ba+1]-b[2*ba],b[2*sd+1]-b[2*sd]
def cross(s,d,b,ax,ba,sg):   # where a cable goes through a slotted side: [(side, from, to, lowest h, highest h)]
    f,H,W=local(b,ax,ba,sg); o=[]; s=[f(p) for p in s]
    for z in(-1,1):
        g=[]
        for i,(a,x,h) in enumerate(s):
            if b[2*ax]-d/2<a<b[2*ax+1]+d/2 and -d/2<h<H+d/2 and W/2-WALL-d/2<z*x<W/2+d/2: g=g if g and g[-1][-1]==i-1 else g+[[]]; g[-1].append(i)
        for q in g:   # one stretch near this wall: a crossing if it gets outside between the two ends of the piece
            if any(z*s[i][1]>W/2 and b[2*ax]<s[i][0]<b[2*ax+1] for i in q): A=[s[i][0] for i in q]; h=[s[i][2] for i in q]; o.append((z,min(A)-d/2,max(A)+d/2,min(h)-d/2,max(h)+d/2))
    return o
def sig(xs,ys,zs,zl,yl,xt,xh,yh,xm,zm,x,zb,ym,zt): return [(xs,ys,zs),(xs,0.,zs),(xs,0.,zl),(xs+50,yl,zl),(xt,yl,zl),(xh,yh,zl),(xh,yh,zm),(xm,165.,zm),(x,275.,zb),(x,ym,zb),(x,ym,zt),(x,628.,zt)]   # signal: into the front trunking, up through the hood, trunking under the Y chain, back into its fixed end
def pw(end,xe,a,x,yc,z,h,y,zt=150.): return end+[(xe,*a),(x,yc,z),(x,652.,z),(*h,z),(*h,zt),(y,628.,zt)]   # power: trunking on the backplate, partition block, trunking under the top, up behind the chain
# name, diameter, colour, bend radius, points, 'S' signal or 'P' power
C=[('Z brake and clamp sensors C21, C62',9.,'violet',32.,sig(-250,75,-180,-61.5,-47.5,506,516,84,513.5,HI(9),450.2,92.,722.,149.3),'S'),
('Sensors C56-C59, 4 cables',10.,'violet',32.,sig(-225,75,-180,-63,-37.9,494,504,83,501.,HI(10),440.4,87.2,722.,150.),'S'),
('X encoder C50',6.,'violet',30.,sig(-90,47.5,-150,-74.5,-42.3,504,518,94.5,511.,LO(6),445.5,79.2,731.,159.3),'S'),
('Z encoder C53',6.,'violet',30.,sig(18,47.5,-150,-74,-35.9,494,508,93.5,501.,LO(6),438.5,79.2,731.,159.3),'S'),
('Flow switch C60',5.,'violet',28.,[(-175,75,-180),(-175,0,-180),(-175,0,-81),(-125,-48,-81),(514,-48,-81),(530,95,-81),(530,95,LO(5)),(528,165,LO(5)),(451.7,275,81),(451.7,450,81),(530,540,77)],'S'),
('Console C30',7.,'yellow',28.,[(-200,75,-180),(-200,0,-180),(-200,0,-72.5),(-150,-48.7,-72.5),(516,-48.7,-72.5),(530,64,-72.5),(530,64,LO(7)+8),(505,15,LO(7)+8),(463,-38,109)],'S'),
('Y1 encoder C51',6.,'violet',24.,[(-55,47.5,-150),(-55,0,-150),(-55,0,-88),(-100,-38,-88),(-318,-38,-88),(-318,8,-88),(-360,35,-88),(-360,35,107),(-374,90,107),(-374,190,107)],'S'),
('Y2 encoder C52',6.,'violet',24.,[(-18,47.5,-150),(-18,0,-150),(-18,0,-88),(27,-38,-88),(360,-38,-88),(360,35,-88),(360,35,107),(374,90,107),(374,190,107)],'S'),
('Spindle C10',9.5,'red',68.,[(446.5,35,-145),(446.5,35,-3.2),(483.5,115,-3.2),(483.5,652,-3.2),(499,741,-3.2),(499,741,150),(499.5,628,150)],'P'),
('X motor C12',7.,'orange',30.,pw([(-90,96,-101.5),(-90,96,-64.8)],405,(96,-64.8),477.5,112.,13.,(489.3,735.),489.8),'P'),('Z motor C15',7.,'orange',30.,pw([(18,103.5,-101.5),(18,103.5,-64.8)],404,(103.5,-64.8),469.5,120.,12.5,(481.7,735.),481.8),'P'),
('Gantry earth C42',5.,'green',30.,pw([(62,119,-110),(62,119,-66)],404,(119,-66),463.6,121.,8.,(475.,741.),474.5),'P'),
('Y1 motor C13',7.,'orange',28.,[(-55,103.5,-101.5),(-55,103.5,-64.8),(-300,103.5,-64.8),(-360,112,-64.8),(-360,112,107),(-356,190,107)],'P'),
('Y2 motor C14',7.,'orange',27.,[(-14,111,-101.5),(-14,111,-66),(60,112,-68),(300,112,-77.1),(360,112,-77.1),(360,112,107),(356,190,107)],'P'),
('Mains, isolator to cabinet C02',11.9,'brown',48.,[(150,91.7,-113),(150,91.7,-74.5),(432,91.7,-74.5),(472,101,-2.3),(472,652,-2.3),(486.5,750,-2.3),(486.5,750,120),(566,753,98),(586.9,680,82.2),(586.9,-4,82.2),(555,-29,108)],'P'),
('Mains lead from the wall C01',11.9,'brown',48.,[(565,830,100),(565,790,100),(594.1,735,92.2),(594.1,-22,92.2),(555,-49,95)],'P')]
def fil(pts,R):   # polyline with round corners; also the tightest radius. Two corners that share a short piece share it in proportion
    V=lambda a,b:[b[k]-a[k] for k in range(3)]; L=lambda v:math.sqrt(sum(x*x for x in v)); n=len(pts); out=[pts[0]]; rm=9e9; need=[0.]*n; ang=[math.pi]*n; seg=[L(V(a,b)) for a,b in zip(pts,pts[1:])]
    for i in range(1,n-1):
        u,w=V(pts[i],pts[i-1]),V(pts[i],pts[i+1]); ang[i]=math.acos(max(-1,min(1,sum(x*y for x,y in zip(u,w))/L(u)/L(w)))); need[i]=0. if math.pi-ang[i]<.02 else R/math.tan(ang[i]/2)
    for i in range(1,n-1):
        if not need[i]: continue
        a,b,c=pts[i-1:i+2]; th=ang[i]; u=[x/seg[i-1] for x in V(b,a)]; w=[x/seg[i] for x in V(b,c)]
        t=need[i]*min(1,seg[i-1]/(need[i-1]+need[i]),seg[i]/(need[i]+need[i+1])); r=t*math.tan(th/2); rm=min(rm,r); bis=[x+y for x,y in zip(u,w)]; lb=L(bis); ce=[b[k]+bis[k]/lb*r/math.sin(th/2) for k in range(3)]
        p,q=[b[k]+u[k]*t for k in range(3)],[b[k]+w[k]*t for k in range(3)]; ph=math.pi-th; m=max(2,round(ph/.2)); e1=[(p[k]-ce[k])/r for k in range(3)]; e2=[(q[k]-ce[k])/r for k in range(3)]
        out+=[tuple(ce[k]+r*(math.sin((1-i/m)*ph)*e1[k]+math.sin(i/m*ph)*e2[k])/math.sin(ph) if abs(math.sin(ph))>1e-6 else b[k] for k in range(3)) for i in range(m+1)]
    out.append(pts[-1]); return [out[0]]+[b for a,b in zip(out,out[1:]) if math.dist(a,b)>.05],rm
def main(bodies=None):   # plain Python: python v6_cable_entry.py [bodies.json]
    def samp(q,s=2.):
        o=[]
        for a,b in zip(q,q[1:]):
            n=max(1,int(math.dist(a,b)/s)); o+=[tuple(a[k]+(b[k]-a[k])*i/n for k in range(3)) for i in range(n)]
        return o+[q[-1]]
    P=[]; K={c[0]:c[5] for c in C}
    for n,d,c,R,p,k in C: q,r=fil(p,R); s=samp(q); P.append((n,d,s)); print('%-36s d %4.1f  length %5.0f  tightest bend %3.0f = %.1f x d'%(n,d,sum(math.dist(a,b) for a,b in zip(q,q[1:])),r,r/d))
    worst=[]
    for i,(n,d,s) in enumerate(P):
        for m,e,t in P[i+1:]:
            g,a=min(((math.dist(a,b)-(d+e)/2,a) for a in s for b in t if abs(a[0]-b[0])<12 and abs(a[1]-b[1])<12 and abs(a[2]-b[2])<12),default=(99,None)); worst.append((g,n,m,a))
    worst.sort(key=lambda w:w[0]); print('cable to cable, closest:'); [print('  %.1f'%g,n,'/',m,[round(v) for v in a]) for g,n,m,a in worst[:8] if a]
    for a,(n,d,s) in ((a,x) for a in('bench and chain end','cabinet') for x in P if K[x[0]]=='P'):   # power to signal, surface to surface
        g=min(((math.dist(u,v)-(d+e)/2,m,u) for m,e,q in P if K[m]=='S' for u in s[::2] for v in q[::2] if (u[2]>38)==(a[0]=='b') and abs(u[0]-v[0])<90 and abs(u[1]-v[1])<90 and abs(u[2]-v[2])<90),default=None)
        if g: print('  power to signal, %-20s %-28s %4.0f to %s at %s'%(a,n,g[0],g[1],[round(v) for v in g[2]]))
    gap=lambda p,b:math.sqrt(sum(max(b[2*k]-p[k],0,p[k]-b[2*k+1])**2 for k in range(3)))
    hood=dict(roof=(X0,X1,*YE,ZR-W,ZR),left=(X0,X0+W,*YE,ZT,ZR),right=(X1-W,X1,*YE,ZT,ZR),sill_front=(X0,X1,YS[0],YS[0]+SW,ZT,SILL),sill_rear=(X0,X1,YS[1]-SW,YS[1],ZT,SILL),floor_front=(X0,X1,YT[0],HY-OPEN/2,ZT,ZF),floor_rear=(X0,X1,HY+OPEN/2,YT[1],ZT,ZF),chain_sweep=SWEEP)
    for h,b in hood.items(): g,n,p=min((gap(p,b)-d/2,n,p) for n,d,s in P for p in s if not(h=='chain_sweep' and p[1]>600)); print('hood %-12s smallest gap %5.1f'%(h,g),n,[round(v) for v in p])
    for m,D,a,b in [('Hood hole',65.,(HX,HY,38.),(HX,HY,74.))]+HOLES:   # cables inside each hole: smallest gap to its wall, and how full it is
        k=max(range(3),key=lambda k:abs(a[k]-b[k])); o=[i for i in range(3) if i!=k]; lo,hi=sorted((a[k],b[k])); hit={}
        for n,d,s in P:
            g=[D/2-math.hypot(p[o[0]]-a[o[0]],p[o[1]]-a[o[1]])-d/2 for p in s if lo<=p[k]<=hi and math.hypot(p[o[0]]-a[o[0]],p[o[1]]-a[o[1]])<D/2+20]
            if g and max(g)>-d: hit[n]=(min(g),d)
        print('  %-48s %d cables, %2.0f %% full, smallest gap %.1f'%(m,len(hit),100*sum(v[1]**2 for v in hit.values())/D**2,min((v[0] for v in hit.values()),default=99)))
    for n,_h,_w,b,ax,(ba,sg),k in DUCTS:   # each cable inside its trunking: room to the real walls, clip fingers, floor and lid; it may go through a slotted side or an end, never the floor or the lid
        f,H,Wd=local(b,ax,ba,sg); o,ar=planes(H,Wd); A=0; near=(99,'')
        for m,d,s in P:
            q=[f(p) for p in s]; q=[v for v in q if b[2*ax]<=v[0]<=b[2*ax+1] and abs(v[1])<Wd/2 and 0<v[2]<H]; X=cross(s,d,b,ax,ba,sg)
            if not q: continue
            run=[v for v in q if not any(x0-2<=v[0]<=x1+2 for z,x0,x1,h0,h1 in X)]; g=min((min(c-nx*x-ny*h for nx,ny,c in o)-d/2 for a,x,h in run),default=99); A+=math.pi*d*d/4*(len(q)>8); near=min(near,(g,m))
            fl=min(min(h-2.,H-1.55-h)-d/2 for a,x,h in q); bad=['']+['WRONG KIND']*(K[m]!=k)+['NO ROOM']*(g<0 or fl<0)+['SIDE: TOO LOW OR HIGH']*any(h0<SIDE or h1>H-LEG for z,x0,x1,h0,h1 in X)
            print('  trunking %-32s %-36s %4.0f to %4.0f  room %4.1f  through a side: %s %s'%(n,m,q[0][0],q[-1][0],g,['%.0f to %.0f at h %.1f to %.1f'%v[1:] for v in X],' '.join(bad)))
        print('  TRUNKING %s, catalogue %gH x %gW, real %g x %g, %.0f long: cables with their full area %.0f %% of the inside, smallest room %.1f %s'%(n,_h,_w,H,Wd,b[2*ax+1]-b[2*ax],100*A/ar,*near))
    for r in bodies or []:
        b=r[4:]
        if not r[3] or r[0].startswith(('Cable run','Cable entry','Motor cable','Signal','Power','Holes','Cable trunk')) or 'Top layer' in r[1]: continue
        for n,d,s in P:
            g=min((gap(p,b)-d/2 for p in s if b[0]-9<p[0]<b[1]+9 and b[2]-9<p[1]<b[3]+9 and b[4]-9<p[2]<b[5]+9),default=9)
            if g<-.3: print('  box touch',n,'/',r[0][:16],r[1][:40],[round(v) for v in b],round(g,1))
def run(_c):
    app=adsk.core.Application.get(); doc=next(d for d in app.documents if d.name=='Type_0_v6.1' or d.name.startswith('Type_0_v6.1 v'))
    if app.activeDocument!=doc: doc.activate()
    root=adsk.fusion.Design.cast(app.activeProduct).rootComponent; print(doc.name,'version',doc.dataFile.versionNumber,'modified',doc.isModified)
    T=adsk.fusion.TemporaryBRepManager.get(); BT=adsk.fusion.BooleanTypes; V=adsk.core.Vector3D.create; P=lambda x,y,z:adsk.core.Point3D.create(x/10,y/10,z/10)
    box=lambda x0,x1,y0,y1,z0,z1:T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),V(1,0,0),V(0,1,0),(x1-x0)/10,(y1-y0)/10,(z1-z0)/10))
    cyl=lambda a,b,d:T.createCylinderOrCone(P(*a),d/20,P(*b),d/20)
    cut=lambda a,b:T.booleanOperation(a,b,BT.DifferenceBooleanType); add=lambda a,b:T.booleanOperation(a,b,BT.UnionBooleanType)
    mm=lambda b:[v*10 for v in(b.boundingBox.minPoint.x,b.boundingBox.maxPoint.x,b.boundingBox.minPoint.y,b.boundingBox.maxPoint.y,b.boundingBox.minPoint.z,b.boundingBox.maxPoint.z)]
    h=box(X0,X1,*YE,ZT,ZR); cut(h,box(X0+W,X1-W,YE[0]-1,YE[1]+1,ZT-1,ZR-W)); add(h,box(X0,X1,*YT,ZT,ZF))
    o=box(HX-OPEN/2,HX+OPEN/2,HY-OPEN/2,HY+OPEN/2,ZT-1,ZF+1); T.booleanOperation(o,T.createBox(adsk.core.OrientedBoundingBox3D.create(P(HX,HY,ZT),V(1,1,0),V(-1,1,0),OPEN/10,OPEN/10,4)),BT.IntersectionBooleanType); cut(h,o)   # octagon: prints without support
    for y in(YS[0],YS[1]-SW): add(h,box(X0+1,X1-1,y,y+SW,ZF-.01,SILL))
    for y in(YT[0]+3,YT[1]-8.5):
        cut(h,box(TIES[0]-1.25,TIES[-1]+1.25,y,y+5.5,ZT-1,ZT+1.9))
        for x in TIES: cut(h,box(x-1.25,x+1.25,y,y+5.5,ZT-1,ZF+1))
    for x,y in SCREWS: cut(h,cyl((x,y,ZT-1),(x,y,ZF+1),4.5))
    pipe={}; bore=None
    for n,d,a,b in HOLES:
        L=math.dist(a,b); u=[(b[i]-a[i])/L for i in range(3)]; q=cyl([a[i]-u[i] for i in range(3)],[b[i]+u[i] for i in range(3)],d); bore=q if bore is None else (add(bore,q),bore)[1]
    for n,d,c,R,p,k in C:
        q,_=fil(p,R); b=None
        for a,e in zip(q,q[1:]):
            s=cyl(a,e,d); b=s if b is None else (add(b,s),b)[1]
            if e!=q[-1]: add(b,T.createSphere(P(*e),d/20))
        pipe[n]=(b,c,k,d)
    duct=[]; samples={n:([tuple(a[k]+(e[k]-a[k])*i/m for k in range(3)) for a,e in zip(q,q[1:]) for m in [max(1,int(math.dist(a,e)/2))] for i in range(m+1)],d) for n,d,c,R,p,k in C for q in [fil(p,R)[0]]}
    for n,_h,_w,b,ax,(ba,sg),k in DUCTS:   # trough and lid of each piece: the data sheet's section, slots, and the fingers to break out where a cable goes through a side
        f,H,Wd=local(b,ax,ba,sg); sd=({0,1,2}-{ax,ba}).pop(); base=b[2*ba+1] if sg>0 else b[2*ba]; mid=(b[2*sd]+b[2*sd+1])/2; a0,a1=b[2*ax],b[2*ax+1]; w1=5. if _h==25 else 7. if _h==37.5 else 9.
        def at(a,s,h): v=[0.]*3; v[ax]=a; v[sd]=mid+s; v[ba]=base-sg*h; return v
        def lb(x0,x1,s0,s1,h0,h1): u,v=at(x0,s0,h0),at(x1,s1,h1); return box(*[g(u[i],v[i]) for i in range(3) for g in(min,max)])
        def vec(a,s,h): u,v=at(0,0,0),at(a,s,h); return V(*[y-x for x,y in zip(u,v)])
        q=lb(a0,a1,-Wd/2,Wd/2,0,2. if H>25 else 1.5); I0,I1=(Wd/2-1.42,H-12.05),(Wd/2-6.75,H-2.75); L=math.dist(I0,I1); us,uh=(I1[0]-I0[0])/L,(I1[1]-I0[1])/L
        for z in(-1,1):
            add(q,lb(a0,a1,*sorted((z*(Wd/2-WALL),z*Wd/2)),0,H-11.7)); add(q,T.createBox(adsk.core.OrientedBoundingBox3D.create(P(*at((a0+a1)/2,z*((I0[0]+I1[0])/2+.65*uh),(I0[1]+I1[1])/2-.65*us)),vec(0,z*us,uh),vec(1,0,0),L/10,(a1-a0)/10,.13)))
        m=int((a1-a0)//12.5); st=[(a0+a1)/2+12.5*(i-(m-1)/2)-2.5 for i in range(m)]
        for x in st: cut(q,lb(x,x+5,-Wd/2-1,Wd/2+1,w1,H))
        for cn,(s,d) in samples.items():
            for z,x0,x1,h0,h1 in cross(s,d,b,ax,ba,sg):
                x0-=.3; x1+=.3; e0=max([x for x in st if x<=x0] or [a0-1]); e1=min([x+5 for x in st if x+5>=x1] or [a1+1]); cut(q,lb(e0,e1,*sorted((z*(Wd/2-7.5),z*(Wd/2+1))),min(w1,h0-.4),H)); print('   break out %d finger(s)%s: %s, %s side, from %.0f to %.0f of its length, for %s'%(round((e1-e0-5)/12.5),' and the strip under them' if h0-.4<w1 else '',n,'+' if z>0 else '-',e0-a0,e1-a0,cn))
        l=lb(a0,a1,-Wd/2,Wd/2,H-1.5,H)
        for z in(-1,1): add(l,lb(a0,a1,*sorted((z*(Wd/2-1.4),z*Wd/2)),H-LEG,H))
        nm='%s: GF-DIN-A7/5 %gH x %gW, %.0f long'%(n,_h,_w,a1-a0); duct+=[(nm+' (floor punching not drawn)',q,'grey'),(nm+', lid',l,'grey')]
    duct.append(('Timber block 38x89 CLS, 60 long, for the front trunking',box(*BLOCK),'wood'))
    runs=[(n+' d %g'%v[3],v[0],v[1]) for n,v in pipe.items()]
    near_path={n+' d %g'%d:([tuple(a[k]+(e[k]-a[k])*i/m for k in range(3)) for a,e in zip(q,q[1:]) for m in [max(1,int(math.dist(a,e)/2))] for i in range(m+1)],d/2+2) for n,d,c,R,p,k in C for q in [fil(p,R)[0]]}
    far=lambda n,w: n in near_path and all(math.sqrt(sum(max(w[2*k]-v[k],0,v[k]-w[2*k+1])**2 for k in range(3)))>near_path[n][1] for v in near_path[n][0])   # the cable's own path never comes near this part's box
    near=[(o.component.name[:18]+'/'+b.name,b,mm(b)) for o in root.occurrences if o.component.name not in(NAME,SIG,POW,DUCT,*OLD) for b in o.component.bRepBodies]; sw=box(*SWEEP); near.append(('CHAIN SWEEP',sw,mm(sw)))
    full=[('TRUNKING '+n,box(*b),'') for n,H,W_,b,*_ in DUCTS]+[duct[-1]]
    items=[('Cable entry hood (PETG)',h,'pr')]+runs+full; drv=[('driver %d'%i,cyl((x,y,ZF+.1),(x,y,ZR+60),9),'') for i,(x,y) in enumerate(SCREWS)]; bad=cand=0
    for i,(n,a,_) in enumerate(items+drv):
        qa=mm(a)
        for m,b,qb in near+[(n2,b2,mm(b2)) for n2,b2,_ in (items+drv)[i+1:]]:
            if 'TRUNKING' in m and n in dict((x[0],1) for x in runs) or n.startswith('driver') and 'TRUNKING' in m: continue   # cables against their own trunking: checked by main()
            if 'CHAIN SWEEP' in m and (qa[3]>600 or n.startswith('driver')) or 'driver' in m and i: continue   # chain cables end in the chain; screws go in with the gantry back and the cables pushed aside
            if all(qa[k]<qb[k+1]-.05 and qb[k]<qa[k+1]-.05 for k in(0,2,4)) and not far(n,qb) and not far(m,qa):
                cand+=1; u=T.copy(a); T.booleanOperation(u,T.copy(b),BT.IntersectionBooleanType)
                if u.volume*1000>.5: cut(u,T.copy(bore))   # what lies in a hole still to be drilled is fine
                if u.volume*1000>.5: bad+=1; print('CLASH',n,'/',m,round(u.volume*1000,1),'mm3',[round(v) for v in mm(u)])
    print('clashes',bad,'| bodies',len(items),'against',len(near),'| solid tests',cand)
    own=0
    for dn,db,_ in duct[:-1]:   # every cable against the real trough and lid
        for n,a,_ in runs:
            u=T.copy(a); T.booleanOperation(u,T.copy(db),BT.IntersectionBooleanType); own+=1
            if u.volume*1000>.5: bad+=1; print('CLASH',n,'/',dn,round(u.volume*1000,1),'mm3',[round(v) for v in mm(u)])
    print('cables against trough and lid: tests',own,'| clashes in all',bad)
    for n,d,a,b in HOLES:   # what each hole goes through
        q=cyl(a,b,d); w=mm(q); L=[]
        for m,x,qb in near:
            if all(w[k]<qb[k+1]-.05 and qb[k]<w[k+1]-.05 for k in(0,2,4)):
                u=T.copy(q); T.booleanOperation(u,T.copy(x),BT.IntersectionBooleanType)
                if u.volume*1000>.5: L.append(m.split('/')[1][:34])
        print('  hole',n,d,L)
    for n,b,k in items+duct[:-1]: print('  ',n,[round(v,1) for v in mm(b)],'solid',b.isSolid,'lumps',b.lumps.count,'cm3 %.1f'%b.volume)
    if not WRITE or bad: print('nothing written, modified',doc.isModified); return
    for o in [o for o in root.occurrences if o.component.name in(NAME,SIG,POW,DUCT,*OLD)]: o.deleteMe()   # this script's own components and the box it replaces
    ap=next((b.appearance for o in root.occurrences for b in o.component.bRepBodies if 'PETG' in b.name and b.appearance),None); des=adsk.fusion.Design.cast(app.activeProduct)
    rgb=dict(red=(205,40,40),orange=(240,140,20),violet=(190,130,255),green=(40,150,60),yellow=(235,205,30),brown=(200,125,70),grey=(150,150,158),wood=(205,165,110))
    def col(c):
        a=des.appearances.itemByName('Cable '+c) or des.appearances.addByCopy(ap,'Cable '+c)
        for q in a.appearanceProperties:
            if q.objectType.endswith('ColorProperty'):
                try: q.value=adsk.core.Color.create(*rgb[c],255)
                except Exception: pass
        return a
    for name,L in((NAME,items[:1]),(SIG,[x for x,v in zip(runs,pipe.values()) if v[2]=='S']),(POW,[x for x,v in zip(runs,pipe.values()) if v[2]=='P']),(DUCT,duct)):
        occ=root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); occ.component.name=name
        for n,b,k in L: r=occ.component.bRepBodies.add(b); r.name=n; r.appearance=ap if k=='pr' else col(k)
        print('added',occ.component.bRepBodies.count,'bodies to',name)
    for n,d,a,b in HOLES:   # cut each hole in the real parts it goes through
        w=mm(cyl(a,b,d))
        for o in [o for o in root.occurrences if o.component.name.startswith(('Bench','Machine','Enclosure'))]:
            for x in list(o.component.bRepBodies):
                qb=mm(x)
                if not all(w[k]<qb[k+1]-.05 and qb[k]<w[k+1]-.05 for k in(0,2,4)): continue
                u=cyl(a,b,d); T.booleanOperation(u,T.copy(x),BT.IntersectionBooleanType)
                if u.volume*1000<.5: continue
                name,v,q0=x.name,x.volume,mm(x); c=o.component; tb=adsk.core.ObjectCollection.create(); tb.add(c.bRepBodies.add(cyl(a,b,d)))
                f=c.features.combineFeatures.createInput(x,tb); f.operation=adsk.fusion.FeatureOperations.CutFeatureOperation; c.features.combineFeatures.add(f)
                y=[z for z in c.bRepBodies if z.name==name and all(abs(i-j)<.01 for i,j in zip(mm(z),q0))]; print('  cut',n,'in',name,'| mm3 %.0f of %.0f expected'%((v-y[0].volume)*1000,u.volume*1000),'lumps',y[0].lumps.count,'same box',len(y))
if __name__=='__main__' and adsk is None:
    import sys,json; main(json.load(open(sys.argv[1],encoding='utf-8')) if len(sys.argv)>1 else None)
