"""Cable entry (D-507, D-508): signal through one printed hood over the 65 mm hole at (530, 80); power apart from it, in at the rear. Replaces the socket box (D-500, D-504).
Run inside Fusion with Type_0_v6.1 open. WRITE = False only checks; True replaces this script's own components. Does not save.
Run with plain Python it checks only the paths: bends, cable to cable, power to signal, hood, holes.
Hood: one PETG print, on its left side (X up), no supports. Open to the front and the rear; a 10 high sill at each end keeps water on the bench out of the hole; slots for cable ties outside each sill.
Power: back from the VFD through the partition block, under the bench top, up behind the Y chain; the mains lead comes in through the rear bay panel. Y1, Y2: straight up from the cabinet into their own frame tubes, motor and encoder in separate holes.
HOLES are drawn as red bodies and are NOT cut in the model. Every cable ends in bare wires at the cabinet (StepperOnline drawings CE5-M5-20, CE2M, CM2M-20).
Cable diameters: spindle 9.5 from igus; the others ASSUMED (makers do not state them). Ends inside the cabinet are approximate. Hoses are not drawn."""
import math
try: import adsk.core, adsk.fusion
except ImportError: adsk=None
WRITE=False; NAME='Cable entry hood (D-507)'; SIG='Signal cables (D-508)'; POW='Power cables (D-508)'; DRILL='Holes to drill (D-508)'; OLD=('Cable run sections (D-507)','Motor cable entry (D-500)')
HX,HY=530.,80.; X0,X1=484.,576.; W=3.5; ZT=74.; ZF=ZT+4; ZR=112.; SILL=84.; YS=(24.,136.); YE=(18.,142.); YT=(2.,158.); OPEN=68.; SW=4.
SCREWS=((490.,10.),(570.,10.),(490.,150.),(570.,150.)); TIES=[496.5+9.5*i for i in range(8)]; SWEEP=(405.,519.,-35.,672.,117.,327.)
LO=lambda d:SILL+d/2+1.3; HI=lambda d:ZR-W-d/2-1
HOLES=[('Bench top, power, behind the Y chain',35.,(488.,738.,38.),(488.,738.,74.)),('Partition block, power',35.,(435.,135.,-9.),(435.,173.,-9.)),('Rear bay panel, mains lead',20.,(565.,796.,100.),(565.,804.,100.))]+[(f'{a} tube, {k}: timber, base plate, tube floor',14.,(x,y,-51. if x>0 else 38.),(x,y,86.5)) for a,x in(('Y1',-360.),('Y2',360.)) for k,y in(('encoder',35.),('motor power',112.))]
def back(xh,yh,z0,xm,zm,x,zb,ym,zt,end):   # signal: from the cabinet up through the hood, out at the back, under the Y chain and back into its fixed end
    return end+[(xh,yh,z0),(xh,yh,zm),(xm,165.,zm),(x,275.,zb),(x,ym,zb),(x,ym,zt),(x,628.,zt)]
def up(x,y0,z0,end): return end+[(x-53,y0,z0),(x-53,128.,-9.),(x-53,215.,-9.),(x-53,330.,-40.),(x,738.,-40.),(x,738.,150.),(x,628.,150.)]   # power: back through the partition block, under the top, up behind the chain
# name, diameter, colour, bend radius, points, 'S' signal or 'P' power
C=[('Sensors C56-C59, 4 cables',10.,'violet',32.,back(504,83,-62,501.,HI(10),439.,86.,722.,150.,[(-250,75,-190),(-250,-12,-170),(-250,-12,-62),(504,-12,-62)]),'S'),
('Z brake and clamp sensors C21, C62',9.,'violet',32.,back(516,84,-62,512.,HI(9),450.,85.3,722.,149.3,[(-225,75,-190),(-225,-23,-170),(-225,-23,-62),(516,-23,-62)]),'S'),
('X encoder C50',6.,'violet',30.,back(508,93.5,-74,501.,LO(6),438.,77.3,731.,159.3,[(-90,47.5,-150),(-90,-12,-150),(-90,-12,-74),(508,-12,-74)]),'S'),
('Z encoder C53',6.,'violet',30.,back(518,94.5,-74,511.,LO(6),447.,77.3,731.,159.3,[(18,47.5,-150),(18,-21,-150),(18,-21,-74),(518,-21,-74)]),'S'),
('Flow switch C60',5.,'violet',28.,[(-175,75,-190),(-175,-29,-170),(-175,-29,-74),(530,-29,-74),(530,95,-74),(530,95,LO(5)),(528,165,LO(5)),(530,275,77),(530,540,77)],'S'),
('Console C30',7.,'yellow',28.,[(-200,75,-190),(-200,-33,-170),(-200,-33,-62),(530,-33,-62),(530,64,-62),(530,64,LO(7)+8),(505,15,LO(7)+8),(463,-38,109)],'S'),
('Y1 encoder C51',6.,'violet',24.,[(-55,47.5,-150),(-55,10,-150),(-55,10,-56),(-300,10,-56),(-360,35,-56),(-360,35,107),(-374,90,107),(-374,190,107)],'S'),
('Y2 encoder C52',6.,'violet',24.,[(-18,47.5,-150),(-18,5,-150),(-18,5,-77),(300,5,-77),(360,35,-77),(360,35,107),(374,90,107),(374,190,107)],'S'),
('Spindle C10',9.5,'red',68.,[(446.5,48,-145),(446.5,48,-9),(446.5,215,-9),(446.5,330,-40),(499.5,738,-40),(499.5,738,150),(499.5,628,150)],'P'),
('X motor C12',7.,'orange',30.,up(489.8,60,-70,[(-90,85,-101.5),(-90,60,-70)]),'P'),('Z motor C15',7.,'orange',30.,up(481.5,68.5,-70,[(18,95,-101.5),(18,68.5,-70)]),'P'),
('Gantry earth C42',5.,'green',30.,up(474.5,76,-70,[(62,95,-108),(62,76,-70)]),'P'),
('Y1 motor C13',7.,'orange',28.,[(-55,95,-101.5),(-55,95,-56),(-300,95,-56),(-360,112,-56),(-360,112,107),(-356,190,107)],'P'),
('Y2 motor C14',7.,'orange',28.,[(-14,95,-101.5),(-14,112,-79.5),(360,112,-79.5),(360,112,107),(356,190,107)],'P'),
('Mains, isolator to cabinet C02',8.,'brown',32.,[(150,86,-116),(150,87,-74),(435,87,-74),(435,130,-20),(435,215,-20),(435,330,-51),(488,749.5,-51),(488,749.5,106),(545,749.5,100),(584,690,78.3),(584,-9,78.3),(534,-14,112)],'P'),
('Mains lead from the wall C01',8.,'brown',32.,[(565,830,100),(565,775,100),(594.5,700,78.3),(594.5,-32,78.3),(562,-32,95)],'P')]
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
    for r in bodies or []:
        b=r[4:]
        if not r[3] or r[0].startswith(('Cable run','Cable entry','Motor cable','Signal','Power','Holes')) or 'Top layer' in r[1]: continue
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
    runs=[(n+' d %g'%v[3],v[0],v[1]) for n,v in pipe.items()]
    near_path={n+' d %g'%d:([tuple(a[k]+(e[k]-a[k])*i/m for k in range(3)) for a,e in zip(q,q[1:]) for m in [max(1,int(math.dist(a,e)/2))] for i in range(m+1)],d/2+2) for n,d,c,R,p,k in C for q in [fil(p,R)[0]]}
    far=lambda n,w: n in near_path and all(math.sqrt(sum(max(w[2*k]-v[k],0,v[k]-w[2*k+1])**2 for k in range(3)))>near_path[n][1] for v in near_path[n][0])   # the cable's own path never comes near this part's box
    near=[(o.component.name[:18]+'/'+b.name,b,mm(b)) for o in root.occurrences if o.component.name not in(NAME,SIG,POW,DRILL,*OLD) for b in o.component.bRepBodies]; sw=box(*SWEEP); near.append(('CHAIN SWEEP',sw,mm(sw)))
    items=[('Cable entry hood (PETG)',h,'pr')]+runs; drv=[('driver %d'%i,cyl((x,y,ZF+.1),(x,y,ZR+60),9),'') for i,(x,y) in enumerate(SCREWS)]; bad=cand=0
    for i,(n,a,_) in enumerate(items+drv):
        qa=mm(a)
        for m,b,qb in near+[(n2,b2,mm(b2)) for n2,b2,_ in (items+drv)[i+1:]]:
            if 'CHAIN SWEEP' in m and (qa[3]>600 or n.startswith('driver')) or 'driver' in m and i: continue   # chain cables end in the chain; screws go in with the gantry back and the cables pushed aside
            if all(qa[k]<qb[k+1]-.05 and qb[k]<qa[k+1]-.05 for k in(0,2,4)) and not far(n,qb) and not far(m,qa):
                cand+=1; u=T.copy(a); T.booleanOperation(u,T.copy(b),BT.IntersectionBooleanType)
                if u.volume*1000>.5: cut(u,T.copy(bore))   # what lies in a hole still to be drilled is fine
                if u.volume*1000>.5: bad+=1; print('CLASH',n,'/',m,round(u.volume*1000,1),'mm3',[round(v) for v in mm(u)])
    print('clashes',bad,'| bodies',len(items),'against',len(near),'| solid tests',cand); hol=[]
    for n,d,a,b in HOLES:   # what each hole goes through
        q=cyl(a,b,d); hol.append((n+' %g'%d,q,'red')); w=mm(q); L=[]
        for m,x,qb in near:
            if all(w[k]<qb[k+1]-.05 and qb[k]<w[k+1]-.05 for k in(0,2,4)):
                u=T.copy(q); T.booleanOperation(u,T.copy(x),BT.IntersectionBooleanType)
                if u.volume*1000>.5: L.append(m.split('/')[1][:34])
        print('  hole',n,d,L)
    for n,b,k in items: print('  ',n,[round(v,1) for v in mm(b)],'solid',b.isSolid,'lumps',b.lumps.count,'cm3 %.1f'%b.volume)
    if not WRITE or bad: print('nothing written, modified',doc.isModified); return
    for o in [o for o in root.occurrences if o.component.name in(NAME,SIG,POW,DRILL,*OLD)]: o.deleteMe()   # this script's own components and the box it replaces
    ap=next((b.appearance for o in root.occurrences for b in o.component.bRepBodies if 'PETG' in b.name and b.appearance),None); des=adsk.fusion.Design.cast(app.activeProduct)
    rgb=dict(red=(205,40,40),orange=(240,140,20),violet=(190,130,255),green=(40,150,60),yellow=(235,205,30),brown=(200,125,70),grey=(170,170,175))
    def col(c):
        a=des.appearances.itemByName('Cable '+c) or des.appearances.addByCopy(ap,'Cable '+c)
        for q in a.appearanceProperties:
            if q.objectType.endswith('ColorProperty'):
                try: q.value=adsk.core.Color.create(*rgb[c],255)
                except Exception: pass
        return a
    for name,L in((NAME,items[:1]),(SIG,[x for x,v in zip(runs,pipe.values()) if v[2]=='S']),(POW,[x for x,v in zip(runs,pipe.values()) if v[2]=='P']),(DRILL,hol)):
        occ=root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); occ.component.name=name
        for n,b,k in L: r=occ.component.bRepBodies.add(b); r.name=n; r.appearance=ap if k=='pr' else col(k)
        print('added',occ.component.bRepBodies.count,'bodies to',name)
if __name__=='__main__' and adsk is None:
    import sys,json; main(json.load(open(sys.argv[1],encoding='utf-8')) if len(sys.argv)>1 else None)
