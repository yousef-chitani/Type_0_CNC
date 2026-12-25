"""Cable entry (D-507): one printed hood over the 65 mm cable hole at (530, 80), and sections of the cable runs through it. Replaces the socket box (D-500, D-504).
Run inside Fusion with Type_0_v6.1 open. WRITE = False only checks; True replaces this script's own components (and the old box). Does not save.
Run with plain Python it checks only the paths: bends, cable to cable, cable to hood, bounding boxes (needs a body list, see main).
Hood: one PETG print, on its left side (X up), no supports. Open to the front and the rear; a 10 high sill at each end keeps water on the bench out of the hole; slots for cable ties outside each sill.
Y1 cables: one plain 25 mm conduit through the two lower front side panels (a 25 hole in each, NOT cut in the model).
Every cable ends in bare wires at the cabinet (StepperOnline drawings CE5-M5-20, CE2M, CM2M-20): it is threaded through the hood and the hole to its terminal. No sockets.
Cable diameters: spindle 9.5 from igus; the others ASSUMED (makers do not state them). Hoses are not drawn."""
import math
try: import adsk.core, adsk.fusion
except ImportError: adsk=None
WRITE=False; NAME='Cable entry hood (D-507)'; RUNS='Cable run sections (D-507)'; OLD='Motor cable entry (D-500)'
HX,HY=530.,80.; X0,X1=484.,576.; W=3.5; ZT=74.; ZF=ZT+4; ZR=112.; SILL=84.; YS=(24.,136.); YE=(18.,142.); YT=(2.,158.); OPEN=68.; SW=4.
SCREWS=((490.,10.),(570.,10.),(490.,150.),(570.,150.)); TIES=[496.5+9.5*i for i in range(8)]; SWEEP=(405.,519.,-35.,672.,117.,327.)
TUBE=(-335.,335.,-54.,95.,25.,21.)   # plain conduit through the two lower front side panels: X from, X to, Y, Z, outside, inside (inside size ASSUMED)
LO=lambda d:SILL+d/2+1.3; HI=lambda d:ZR-W-d/2-1; B=lambda d:ZT+d/2+.3
def rear(xh,yh,xm,z,d,xc): b=B(d); return [(xh,yh,-60.),(xh,yh,z),(xm,165.,z),(xc,275.,b),(xc,722.,b),(xc,722.,b+68),(xc,628.,b+68)]   # out at the back, under the Y chain, back into its fixed end
def y2(xh,yh,xm,d,ya,yb,xe): z=LO(d); return [(xh,yh,-60.),(xh,yh,z),(xm,15.,z),(xm-42,ya,B(d)),(432.,yb,B(d)+3),(xe,yb,93.),(xe,40.,93.)]
def y1(xh,yh,xm,d,ya,yb,xe): z=LO(d); return [(xh,yh,-60.),(xh,yh,z),(xm,15.,z),(xm-42,ya,B(d)),(425.,yb,B(d)+1),(345.,yb,95.),(xe,yb,95.),(xe,40.,95.)]
# name, diameter, colour, bend radius, points
C=[('Spindle C10',9.5,'red',68.,[(553,76,-60),(553,76,102.5),(556,225,102.5),(577,420,80),(577,560,80),(577,760,150),(438,760,150),(438,628,150)]),
('Sensors C56-C59, 4 cables',10.,'violet',34.,rear(505,84,500.,HI(10),10.,449.)),('Z brake and clamp sensors C21, C62',9.,'violet',34.,rear(516,84,511.5,HI(9),9.,459.5)),
('X motor C12',7.,'orange',34.,rear(526,84,521.5,HI(7),7.,468.5)),('Z motor C15',7.,'orange',34.,rear(535.5,84,531.,HI(7),7.,476.5)),
('Gantry earth C42',5.,'green',34.,rear(522,98,534.5,LO(5),5.,483.5)),('X encoder C50',6.,'violet',34.,rear(530,98,542.,LO(6),6.,490.)),('Z encoder C53',6.,'violet',34.,rear(538,98,549.,LO(6),6.,497.)),
('Flow switch C60',5.,'violet',30.,[(546,97,-60),(546,97,LO(5)),(556,165,LO(5)),(556,275,77),(556,540,77)]),
('Console C30',7.,'yellow',28.,[(507,66,-60),(507,66,LO(7)+8),(499,15,LO(7)+8),(463,-38,109)]),
('Y2 motor C14',7.,'orange',28.,y2(515.5,59,509.,7.,-9.,-30.,370.)),('Y2 encoder C52',6.,'violet',24.,y2(524.5,57.5,518.5,6.,-17.,-38.,362.)),
('Y1 motor C13',7.,'orange',28.,y1(533,57.5,528.,7.,-25.,-50.,-358.)),('Y1 encoder C51',6.,'violet',24.,y1(541.5,57,537.5,6.,-33.,-58.,-366.)),
('Mains C02',8.,'brown',32.,[(550,64,-60),(550,64,LO(8)+2),(553,12,LO(8)+3),(524,-13,104)])]
def fil(pts,R):   # polyline with round corners; also the tightest radius
    V=lambda a,b:[b[k]-a[k] for k in range(3)]; L=lambda v:math.sqrt(sum(x*x for x in v)); out=[pts[0]]; rm=9e9
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        u,w=V(b,a),V(b,c); lu,lw=L(u),L(w); u=[x/lu for x in u]; w=[x/lw for x in w]; th=math.acos(max(-1,min(1,sum(x*y for x,y in zip(u,w)))))
        if math.pi-th<.02: continue
        t=min(R/math.tan(th/2),lu*.5 if a!=pts[0] else lu,lw*.5 if c!=pts[-1] else lw); r=t*math.tan(th/2); rm=min(rm,r); bis=[x+y for x,y in zip(u,w)]; lb=L(bis); ce=[b[k]+bis[k]/lb*r/math.sin(th/2) for k in range(3)]
        p,q=[b[k]+u[k]*t for k in range(3)],[b[k]+w[k]*t for k in range(3)]; ph=math.pi-th; n=max(2,round(ph/.2)); e1=[(p[k]-ce[k])/r for k in range(3)]; e2=[(q[k]-ce[k])/r for k in range(3)]
        out+=[tuple(ce[k]+r*(math.sin((1-i/n)*ph)*e1[k]+math.sin(i/n*ph)*e2[k])/math.sin(ph) if abs(math.sin(ph))>1e-6 else b[k] for k in range(3)) for i in range(n+1)]
    out.append(pts[-1]); return [out[0]]+[b for a,b in zip(out,out[1:]) if math.dist(a,b)>.05],rm
def main(bodies=None):   # plain Python: python v6_cable_entry.py [bodies.json]
    def samp(q,s=2.):
        o=[]
        for a,b in zip(q,q[1:]):
            n=max(1,int(math.dist(a,b)/s)); o+=[tuple(a[k]+(b[k]-a[k])*i/n for k in range(3)) for i in range(n)]
        return o+[q[-1]]
    P=[]
    for n,d,c,R,p in C: q,r=fil(p,R); s=samp(q); P.append((n,d,s)); print('%-36s d %4.1f  length %5.0f  tightest bend %3.0f = %.1f x d'%(n,d,sum(math.dist(a,b) for a,b in zip(q,q[1:])),r,r/d))
    worst=[]
    for i,(n,d,s) in enumerate(P):
        for m,e,t in P[i+1:]:
            g,a=min(((math.dist(a,b)-(d+e)/2,a) for a in s for b in t if abs(a[0]-b[0])<12 and abs(a[1]-b[1])<12 and abs(a[2]-b[2])<12),default=(99,None)); worst.append((g,n,m,a))
    worst.sort(key=lambda w:w[0]); print('cable to cable, closest:'); [print('  %.1f'%g,n,'/',m,[round(v) for v in a]) for g,n,m,a in worst[:8] if a]
    gap=lambda p,b:math.sqrt(sum(max(b[2*k]-p[k],0,p[k]-b[2*k+1])**2 for k in range(3)))
    hood=dict(roof=(X0,X1,*YE,ZR-W,ZR),left=(X0,X0+W,*YE,ZT,ZR),right=(X1-W,X1,*YE,ZT,ZR),sill_front=(X0,X1,YS[0],YS[0]+SW,ZT,SILL),sill_rear=(X0,X1,YS[1]-SW,YS[1],ZT,SILL),floor_front=(X0,X1,YT[0],HY-OPEN/2,ZT,ZF),floor_rear=(X0,X1,HY+OPEN/2,YT[1],ZT,ZF),chain_sweep=SWEEP)
    for h,b in hood.items(): g,n,p=min((gap(p,b)-d/2,n,p) for n,d,s in P for p in s if not(h=='chain_sweep' and p[1]>600)); print('hood %-12s smallest gap %5.1f'%(h,g),n,[round(v) for v in p])
    print('hole: ',min((HX and 32.5-math.hypot(p[0]-HX,p[1]-HY)-d/2,n) for n,d,s in P for p in s if 38<=p[2]<=ZT)); print('bench: lowest cable underside above the top',min((p[2]-d/2-ZT,n) for n,d,s in P for p in s if math.hypot(p[0]-HX,p[1]-HY)>33 and p[2]>38))
    q=[(n,d,p) for n,d,s in P for p in s if TUBE[0]<p[0]<TUBE[1] and n[:2]=='Y1']; print('conduit: smallest gap',min((TUBE[5]/2-math.hypot(p[1]-TUBE[2],p[2]-TUBE[3])-d/2,n) for n,d,p in q)); print('hole filled %.0f %%'%(100*sum(d*d for _,d,_ in P)/65**2))
    for r in bodies or []:
        b=r[4:]
        if not r[3] or r[0].startswith(OLD[:12]) or 'Top layer' in r[1]: continue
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
    tube=cyl((TUBE[0],*TUBE[2:4]),(TUBE[1],*TUBE[2:4]),TUBE[4]); cut(tube,cyl((TUBE[0]-1,*TUBE[2:4]),(TUBE[1]+1,*TUBE[2:4]),TUBE[5]))
    runs=[('Conduit 25 for the Y1 cables (PROPOSED)',tube,'grey')]
    for n,d,c,R,p in C:
        q,_=fil(p,R); b=None
        for a,e in zip(q,q[1:]):
            s=cyl(a,e,d); b=s if b is None else (add(b,s),b)[1]
            if e!=q[-1]: add(b,T.createSphere(P(*e),d/20))
        runs.append((n+' d %g'%d,b,c))
    near=[(o.component.name[:18]+'/'+b.name,b,mm(b)) for o in root.occurrences if o.component.name not in(NAME,RUNS,OLD) for b in o.component.bRepBodies]; sw=box(*SWEEP); near.append(('CHAIN SWEEP',sw,mm(sw)))
    items=[('Cable entry hood (PETG)',h,'pr')]+runs; drv=[('driver %d'%i,cyl((x,y,ZF+.1),(x,y,ZR+60),9),'') for i,(x,y) in enumerate(SCREWS)]; bad=cand=0
    for i,(n,a,_) in enumerate(items+drv):
        qa=mm(a)
        for m,b,qb in near+[(n2,b2,mm(b2)) for n2,b2,_ in (items+drv)[i+1:]]:
            if 'CHAIN SWEEP' in m and (qa[3]>600 or n.startswith('driver')) or 'driver' in m and i: continue   # chain cables end in the chain; screws go in with the gantry back and the cables pushed aside
            if all(qa[k]<qb[k+1]-.05 and qb[k]<qa[k+1]-.05 for k in(0,2,4)):
                cand+=1; u=T.copy(a); T.booleanOperation(u,T.copy(b),BT.IntersectionBooleanType)
                if u.volume*1000>.5:
                    ok='Lower Front Cheek' in m; bad+=not ok; print('hole to drill' if ok else 'CLASH',n,'/',m,round(u.volume*1000,1),'mm3',[round(v) for v in mm(u)])
    print('clashes',bad,'| bodies',len(items),'against',len(near),'| solid tests',cand)
    for n,b,k in items: print('  ',n,[round(v,1) for v in mm(b)],'solid',b.isSolid,'lumps',b.lumps.count,'cm3 %.1f'%b.volume)
    if not WRITE or bad: print('nothing written, modified',doc.isModified); return
    for o in [o for o in root.occurrences if o.component.name in(NAME,RUNS,OLD)]: o.deleteMe()   # this script's own components and the box it replaces
    ap=next((b.appearance for o in root.occurrences for b in o.component.bRepBodies if 'PETG' in b.name and b.appearance),None); des=adsk.fusion.Design.cast(app.activeProduct)
    rgb=dict(red=(205,40,40),orange=(240,140,20),violet=(190,130,255),green=(40,150,60),yellow=(235,205,30),brown=(200,125,70),grey=(170,170,175))
    def col(c):
        a=des.appearances.itemByName('Cable '+c) or des.appearances.addByCopy(ap,'Cable '+c)
        for q in a.appearanceProperties:
            if q.objectType.endswith('ColorProperty'):
                try: q.value=adsk.core.Color.create(*rgb[c],255)
                except Exception: pass
        return a
    for name,L in((NAME,items[:1]),(RUNS,runs)):
        occ=root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); occ.component.name=name
        for n,b,k in L: r=occ.component.bRepBodies.add(b); r.name=n; r.appearance=ap if k=='pr' else col(k)
        print('added',occ.component.bRepBodies.count,'bodies to',name)
if __name__=='__main__' and adsk is None:
    import sys,json; main(json.load(open(sys.argv[1],encoding='utf-8')) if len(sys.argv)>1 else None)
