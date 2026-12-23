"""Concept sketch: low sloped HMI console (23 Dec 2026, not approved). Run inside Fusion AFTER v6_small_enclosure_sketch.py,
with that unsaved sketch document active. One flat control panel (e-stop, reset, stop, isolator), a custom 12 x 6 key board with
two encoders on it, and the owner's 27in monitor on an arm (ROUGH arm); a touchscreen can replace the monitor later. The isolator, the two 22 mm
buttons and the monitor are the bodies from Type_0_v6; e-stop, keys and encoders are ROUGH. Re-runnable."""
import adsk.core, adsk.fusion, math
# mm. p = distance out from the bay front (Y = -100)
X0,X1=345.5,599.5                      # 254 wide: fits the 256 bed of the P1S
A=(212.,110.); E=(95.,178.); TOP=(85.4,300.); ZB=74.; W=3.
PITCH,NX,NY=19.05,12,6                 # key grid
MC=(531.,-227.,662.)                   # 27in monitor: centre x, back plane y, centre z, in the drawn arm position
def tidy(enc,doors,T):
    """Take out extrusion nothing needs now (owner, 23 Dec 2026): the monitor spine and its top bar, the bay's bottom rails
    (posts and panels fix to the worktop) and front mid rail (behind the console); the two right 2040 rails become 2020."""
    c=enc.component; bb=lambda b:[v*10 for v in (b.boundingBox.minPoint.z,b.boundingBox.maxPoint.z)]; cut=0
    for b in list(c.bRepBodies):
        z0,z1=bb(b); n=b.name
        if n.startswith('2020 monitor') or n=='2020 Vendor L870:8' or (n.startswith('2020 bay rail') and z1<300):
            cut+=round(max(b.boundingBox.maxPoint.x-b.boundingBox.minPoint.x,b.boundingBox.maxPoint.y-b.boundingBox.minPoint.y,b.boundingBox.maxPoint.z-b.boundingBox.minPoint.z)*10); print('removed',n,round(z0),round(z1)); b.deleteMe()
    old=[b for b in c.bRepBodies if b.name.startswith('2040 Vendor')]
    if old:
        for n in ('2020 Vendor L870:2','2020 Vendor L870:4'):      # left top rail and left bellows track, mirrored in place
            s=next(b for b in c.bRepBodies if b.name==n); t=T.copy(s); m=adsk.core.Matrix3D.create(); m.translation=adsk.core.Vector3D.create(67,0,0)
            T.transform(t,m); nb=c.bRepBodies.add(t); nb.name=n+' right'; nb.appearance=s.appearance
        for b in old: b.deleteMe()
        w=next(b for b in c.bRepBodies if b.name.startswith('ACP Upper Side Right')); a=w.appearance; w.deleteMe()
        nb=c.bRepBodies.add(T.createBox(adsk.core.OrientedBoundingBox3D.create(adsk.core.Point3D.create(33.5,35.5,70.7),adsk.core.Vector3D.create(1,0,0),adsk.core.Vector3D.create(0,1,0),.4,87,33.4)))
        nb.name='ACP Upper Side Right (4mm) 870x334'; nb.appearance=a
    # bay back and side panels run down to the worktop (Z 74) now the bottom rails are gone
    for comp,pre,new in ((c,'ACP bay rear','ACP bay rear 245x446'),(doors.component,'ACP bay side door','ACP bay side door 866x442')):
        b=next(b for b in comp.bRepBodies if b.name.startswith(pre)); q=b.boundingBox
        if q.minPoint.z>7.7:
            lo,hi,ap=q.minPoint,q.maxPoint,b.appearance; z0=7.4 if 'rear' in pre else 7.6; b.deleteMe()
            nb=comp.bRepBodies.add(T.createBox(adsk.core.OrientedBoundingBox3D.create(adsk.core.Point3D.create((lo.x+hi.x)/2,(lo.y+hi.y)/2,(z0+hi.z)/2),adsk.core.Vector3D.create(1,0,0),adsk.core.Vector3D.create(0,1,0),hi.x-lo.x,hi.y-lo.y,hi.z-z0)))
            nb.name=new; nb.appearance=ap
    tot=0
    for b in c.bRepBodies:
        if b.name.startswith('2020'):
            q=b.boundingBox; tot+=max(q.maxPoint.x-q.minPoint.x,q.maxPoint.y-q.minPoint.y,q.maxPoint.z-q.minPoint.z)*10
    print('cut',cut,'2020 left',round(tot),'pieces',sum(b.name.startswith('2020') for b in c.bRepBodies))
def run(_c):
    app=adsk.core.Application.get(); des=adsk.fusion.Design.cast(app.activeProduct); root=des.rootComponent
    occ={o.component.name:o for o in root.occurrences}
    assert 'Monitor and controls' in occ and app.activeDocument.name.startswith('Untitled')
    if 'Console A (sloped)' in occ: occ['Console A (sloped)'].deleteMe()
    T=adsk.fusion.TemporaryBRepManager.get(); P=adsk.core.Point3D.create; V=adsk.core.Vector3D.create; BT=adsk.fusion.BooleanTypes
    old=occ['Monitor and controls']; enc=occ['Enclosure (smaller)']; old.isLightBulbOn=False
    for b in enc.component.bRepBodies:
        if b.name.startswith('ACP bay front'): b.isLightBulbOn=False
    tidy(enc,occ['Doors (hide to see inside)'],T)
    ob=list(old.component.bRepBodies); eb=list(enc.component.bRepBodies)
    ap=lambda l,n:next(b.appearance for b in l if b.name.startswith(n)); nm=lambda n:next(b.appearance for b in ob if b.name==n)
    white=ap(eb,'ACP bay roof'); black=ap(ob,'27in Portrait'); alu=ap(ob,'VESA'); red=nm('Body1 (8)'); yellow=nm('Body1 (12)'); green=nm('Body9 (4)')
    o=root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); c=o.component; c.name='Console A (sloped)'
    def add(t,n,a):
        b=c.bRepBodies.add(t); b.name=n
        if a: b.appearance=a
        return b
    def frame(a,b):
        dy,dz=-(b[0]-a[0]),b[1]-a[1]; L=math.hypot(dy,dz); u=(dy/L,dz/L); return (-100-a[0],a[1]),u,(-u[1],u[0]),L
    face=frame(E,TOP); shelf=frame(A,E)
    def pt(f,u,n): o0,uu,nn,_=f; return (o0[0]+uu[0]*u+nn[0]*n,o0[1]+uu[1]*u+nn[1]*n)
    def abox(x0,x1,y0,y1,z0,z1): return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/20,(y0+y1)/20,(z0+z1)/20),V(1,0,0),V(0,1,0),(x1-x0)/10,(y1-y0)/10,(z1-z0)/10))
    def box(f,x0,x1,u0,u1,n0,n1):
        y,z=pt(f,(u0+u1)/2,(n0+n1)/2)
        return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/20,y/10,z/10),V(1,0,0),V(0,f[1][0],f[1][1]),(x1-x0)/10,(u1-u0)/10,(n1-n0)/10))
    def cyl(f,x,u,n0,n1,d,d2=None):
        a,b=pt(f,u,n0),pt(f,u,n1); return T.createCylinderOrCone(P(x/10,a[0]/10,a[1]/10),d/20,P(x/10,b[0]/10,b[1]/10),(d2 or d)/20)
    def prism(poly,x0,x1):
        sk=c.sketches.add(c.yZConstructionPlane); L=sk.sketchCurves.sketchLines
        q=[sk.modelToSketchSpace(P(0,(-100-p)/10,z/10)) for p,z in poly]
        for i in range(len(q)): L.addByTwoPoints(q[i],q[(i+1)%len(q)])
        e=c.features.extrudeFeatures; i=e.createInput(sk.profiles.item(0),adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        i.startExtent=adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(x0/10))
        i.setDistanceExtent(False,adsk.core.ValueInput.createByReal((x1-x0)/10)); b=e.add(i).bodies.item(0)
        t=T.copy(b); b.deleteMe(); sk.deleteMe(); return t
    def meet(f,g):
        (y0,z0),(uy,uz)=pt(f,0,-W),f[1]; (y1,z1),(vy,vz)=pt(g,0,-W),g[1]
        d=uy*vz-uz*vy; k=((y1-y0)*vz-(z1-z0)*vy)/d; return (-100-(y0+uy*k),z0+uz*k)
    shell=prism([(0,ZB),(A[0],ZB),A,E,TOP,(0,TOP[1])],X0,X1)
    y,z=pt(face,face[3],-W); a0=pt(shelf,0,-W); ap0=(-100-a0[0],a0[1])
    sl=(E[1]-A[1])/(A[0]-E[0]); tp=(-100-y)+(z-(TOP[1]-W))*(face[1][0]/face[1][1])
    inner=[(-1,ZB+W),(A[0]-W,ZB+W),(A[0]-W,ap0[1]-(A[0]-W-ap0[0])*sl),meet(shelf,face),(tp,TOP[1]-W),(-1,TOP[1]-W)]
    T.booleanOperation(shell,prism(inner,X0+W,X1-W),BT.DifferenceBooleanType)
    xc=(X0+X1)/2; U=61.; PT=3.
    # one flat control panel: 3 mm black acrylic, laser cut, over a window in the printed shell
    plate=box(face,xc-122,xc+122,8,114,0,PT)
    XE,XG,XR,XI=388.,441.,482.,552.     # e-stop, green reset, red stop, isolator
    holes=[cyl(face,XE,U,-9,9,22.3),cyl(face,XG,U,-9,9,22.3),cyl(face,XR,U,-9,9,22.3),cyl(face,XI,U,-9,9,22)]+[cyl(face,XI+i*18,U+j*18,-9,9,3.5) for i in(-1,1) for j in(-1,1)]
    for h in holes: T.booleanOperation(plate,h,BT.DifferenceBooleanType)
    T.booleanOperation(shell,box(face,xc-114,xc+114,16,106,-W-2,1),BT.DifferenceBooleanType)
    # real parts: panel rear face <- plane yr (rear group), panel front face <- plane yf (front group)
    def place(sel,xo,zo,X,yf,yr,rear):
        Yv=(-face[2][0],-face[2][1]); Zv=face[1]; n=0
        for b in ob:
            q=b.boundingBox; v=[k*10 for k in (q.minPoint.x,q.maxPoint.x,q.minPoint.y,q.maxPoint.y,q.minPoint.z,q.maxPoint.z)]
            if not b.name.startswith('Body') or not sel(v): continue
            rr=rear(v); r0=pt(face,U,0 if rr else PT); yref=yr if rr else yf
            M=adsk.core.Matrix3D.create(); M.setWithCoordinateSystem(P((X-xo)/10,(r0[0]-yref*Yv[0]-zo*Zv[0])/10,(r0[1]-yref*Yv[1]-zo*Zv[1])/10),V(1,0,0),V(0,*Yv),V(0,*Zv))
            t=T.copy(b); T.transform(t,M); add(t,b.name,b.appearance); n+=1
        return n
    ni=place(lambda v:v[1]<414,380.9,172.,XI,-103.,-102.,lambda v:v[2]>-102.5)
    small=lambda v:v[1]-v[0]<60
    ng=place(lambda v:small(v) and v[0]>=460 and v[1]<=508 and v[5]<=168.5 and v[4]>=137,486.5,153.,XG,-103.9,-99.5,lambda v:v[2]>=-99.8)
    nr=place(lambda v:small(v) and v[0]>=470 and v[1]<=503 and v[4]>=170,486.5,191.,XR,-103.9,-99.5,lambda v:v[2]>=-99.8)
    add(plate,'Control panel 244x106x3, one piece',black)
    add(cyl(face,XE,U,PT,PT+1.5,60),'ROUGH e-stop collar 60',yellow); add(cyl(face,XE,U,PT+1.5,22,28),'ROUGH e-stop neck',black)
    add(cyl(face,XE,U,22,36,40),'ROUGH e-stop mushroom 40 (E08)',red); add(cyl(face,XE,U,-52,PT,22),'ROUGH e-stop body',black)
    # custom keyboard, let into the shelf
    kw,kd=NX*PITCH,NY*PITCH; u0=(shelf[3]-kd)/2+3; x0=xc-kw/2
    T.booleanOperation(shell,box(shelf,x0-1.5,x0+kw+1.5,u0-1.5,u0+kd+1.5,-W-4,2),BT.DifferenceBooleanType)
    add(box(shelf,x0-1,x0+kw+1,u0-1,u0+kd+1,-1.5,0),'Key plate 231x116x1.5',black); add(box(shelf,x0,x0+kw,u0,u0+kd,-8.1,-6.5),'Keyboard PCB 229x114x1.6',green)
    col={(0,5):green,(1,5):yellow,(2,5):red}
    for i in range(NX):
        for j in range(NY):
            cx,cu=x0+(i+.5)*PITCH,u0+(j+.5)*PITCH
            if j==5 and i>=NX-2: add(cyl(shelf,cx,cu,0,14,15),'ROUGH encoder knob 15 (%s)'%('feed' if i==NX-2 else 'spindle'),alu); continue
            jog=i>=NX-3 and j<3
            add(box(shelf,cx-9,cx+9,cu-9,cu+9,3,11),'ROUGH key',col.get((i,j)) or (alu if jog else white))
    add(shell,'Console shell, printed, 254 wide, 3 mm wall',white)
    # monitor for now: the owner's 27in on an arm, bolted to a 12 mm ply plate that closes the bay front above the console
    m=adsk.core.Matrix3D.create(); m.translation=V((MC[0]-531)/10,(MC[1]+104)/10,(MC[2]-584)/10)
    for b in ob:
        if b.name.startswith(('VESA 100','27in','Bezel')): t=T.copy(b); T.transform(t,m); add(t,b.name,b.appearance)
    add(abox(345,590,-100,-88,297,520),'Arm mounting plate, 12 mm ply 245x223',white)
    J1,J2,J3=(467.,-140.),(634.,-178.),(MC[0],MC[1]+30)
    def bar(p,q,d): return T.createCylinderOrCone(P(*[k/10 for k in p]),d/20,P(*[k/10 for k in q]),d/20)
    add(abox(437,497,-110,-100,400,510),'ROUGH arm wall plate',alu); add(abox(455,479,-140,-110,425,455),'ROUGH arm wall bracket',alu)
    add(bar((*J1,420),(*J1,460),40),'ROUGH arm joint 1',black); add(bar((*J1,470),(*J2,470),28),'ROUGH arm link 1',alu)
    add(bar((*J2,455),(*J2,515),40),'ROUGH arm joint 2',black); add(bar((*J2,500),(*J3,MC[2]),30),'ROUGH arm link 2',alu)
    add(bar((*J3,MC[2]-25),(*J3,MC[2]+25),36),'ROUGH arm joint 3',black); add(bar((*J3,MC[2]),(MC[0],MC[1]+4,MC[2]),30),'ROUGH arm head',black)
    print('bodies: isolator',ni,'green',ng,'red',nr,'| shell depth behind the panel at its middle %.0f'%(-100-pt(face,U,0)[0]))
