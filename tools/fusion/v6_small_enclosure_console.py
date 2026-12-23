"""Concept sketch: sloped HMI console A (23 Dec 2026, not approved). Run inside Fusion AFTER v6_small_enclosure_sketch.py,
with that unsaved sketch document active. Screen and keyboard are the makers' sizes (screen depth unknown); knobs, e-stop and hold button are ROUGH;
the isolator and the switch plate (e-stop, buttons, VFD keypad) are the real bodies from Type_0_v6. Re-runnable."""
import adsk.core, adsk.fusion, math
# mm. p = distance out from the bay front (Y = -100)
X0,X1=345.5,599.5                      # 254 wide: fits the 256 bed of the P1S
A=(212.,110.); E=(95.,178.); TOP=(40.,880.); ZB=74.; W=3.
SCREEN=dict(w=225.4,h=379.1,d=15.,aw=194.,ah=345.1,u=268.,off=5.)   # Waveshare 15.6inch HDMI LCD drawing; DEPTH not published (rough), active offset scaled off the drawing
KB=dict(w=220.,d=118.,h=16.)                              # Adafruit 857, seller's size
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
    T=adsk.fusion.TemporaryBRepManager.get(); P=adsk.core.Point3D.create; V=adsk.core.Vector3D.create
    BT=adsk.fusion.BooleanTypes
    old=occ['Monitor and controls']; enc=occ['Enclosure (smaller)']
    old.isLightBulbOn=False
    for b in enc.component.bRepBodies:
        if b.name.startswith('ACP bay front'): b.isLightBulbOn=False
    def app_of(o,n): return next(b.appearance for b in o.component.bRepBodies if b.name.startswith(n))
    tidy(enc,occ['Doors (hide to see inside)'],T)
    white=app_of(enc,'ACP bay roof'); black=app_of(old,'27in Portrait'); blue=app_of(old,'27in Active'); alu=app_of(old,'VESA')
    ye=next((a for a in des.appearances if 'yellow' in a.name.lower()),None)
    o=root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); c=o.component; c.name='Console A (sloped)'
    def add(t,n,a):
        b=c.bRepBodies.add(t); b.name=n
        if a: b.appearance=a
        return b
    def frame(a,b):   # point a, unit up u, unit outward normal n, as (y,z)
        dy,dz=-(b[0]-a[0]),b[1]-a[1]; L=math.hypot(dy,dz); u=(dy/L,dz/L); return (-100-a[0],a[1]),u,(-u[1],u[0]),L
    face=frame(E,TOP); shelf=frame(A,E)
    def pt(f,u,n): o0,uu,nn,_=f; return (o0[0]+uu[0]*u+nn[0]*n,o0[1]+uu[1]*u+nn[1]*n)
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
    shell=prism([(0,ZB),(A[0],ZB),A,E,TOP,(0,TOP[1])],X0,X1)
    def off(f,u): y,z=pt(f,u,-W); return (-100-y,z)
    # inner corner between shelf and face: intersect the two offset lines
    def meet(f,g):
        (y0,z0),(uy,uz)=pt(f,0,-W),f[1]; (y1,z1),(vy,vz)=pt(g,0,-W),g[1]
        d=uy*vz-uz*vy; s=((y1-y0)*vz-(z1-z0)*vy)/d; return (-100-(y0+uy*s),z0+uz*s)
    m=meet(shelf,face); t0=off(face,face[3]); a0=off(shelf,0)
    # inside: open to the bay below Z 540, 3 mm back above it
    inner=[(-1,ZB+W),(A[0]-W,ZB+W),(A[0]-W,a0[1]-(A[0]-W-a0[0])*(E[1]-A[1])/(A[0]-E[0])),m,(t0[0]+W*.08,TOP[1]-W),(W,TOP[1]-W),(W,543),(-1,543)]
    T.booleanOperation(shell,prism(inner,X0+W,X1-W),BT.DifferenceBooleanType)
    xc=(X0+X1)/2; s=SCREEN
    cuts=[box(face,xc-s['w']/2-.5,xc+s['w']/2+.5,s['u']-.5,s['u']+s['h']+.5,-W-3,1)]
    # screen
    glass=box(face,xc-s['w']/2,xc+s['w']/2,s['u'],s['u']+s['h'],-s['d'],0); add(glass,'Waveshare 15.6in open frame 225.4x379.1 (depth ROUGH 15)',black)
    b=(s['h']-s['ah'])/2; add(box(face,xc-s['aw']/2+s['off'],xc+s['aw']/2+s['off'],s['u']+b,s['u']+b+s['ah'],0,.6),'Active area 194x345.1',blue)
    # control plate, 3 thick, on the face
    plate=box(face,xc-122,xc+122,10,255,0,3)
    U1,U2,UE=198.,72.,200.   # switch plate row, isolator and knob row, e-stop
    holes=[box(face,422,578,U1-43,U1+43,-9,9),box(face,359.5,414.5,U2-39,U2+39,-9,9)]
    kn=[462.,546.]; ex=382.
    holes+=[cyl(face,x,U2,-9,9,7.2) for x in kn]+[cyl(face,ex,UE,-9,9,22.5)]
    for h in holes+cuts: T.booleanOperation(shell,h,BT.DifferenceBooleanType)
    for h in holes: T.booleanOperation(plate,h,BT.DifferenceBooleanType)
    add(shell,'Console shell, printed, 254 wide, 3 mm wall',white); add(plate,'Control plate 244x245x3',black)
    # real parts: old mounting plane y=-104, centre height zc -> plate surface at U1
    def place(sel,zc,dx,yref,U1):
        f=face; Yv=(-f[2][0],-f[2][1]); Zv=f[1]; q=pt(f,U1,3)
        org=(q[0]-yref*Yv[0]-zc*Zv[0],q[1]-yref*Yv[1]-zc*Zv[1])
        M=adsk.core.Matrix3D.create(); M.setWithCoordinateSystem(P(dx/10,org[0]/10,org[1]/10),V(1,0,0),V(0,*Yv),V(0,*Zv)); n=0
        for b in old.component.bRepBodies:
            q=b.boundingBox; x=q.minPoint.x*10
            if b.name.startswith(('Body',)) and sel(x):
                t=T.copy(b); T.transform(t,M); add(t,b.name,b.appearance); n+=1
        return n
    print('real bodies: isolator',place(lambda x:x<414,172,6,-103,U2),'switch plate',place(lambda x:x>=414,172,0,-98,U1))
    for x,n in zip(kn,('feed','spindle')):
        add(cyl(face,x,U2,3,6,44),'ROUGH %s override dial'%n,alu); add(cyl(face,x,U2,6,24,32,28),'ROUGH %s override knob'%n,black)
        add(box(face,x-6.75,x+6.75,U2-6.5,U2+6.5,-9.5,-3),'Encoder body 13.5x13x6.5 (Bourns PEC11R)',alu); add(cyl(face,x,U2,-3,3,7),'Encoder bush M7',alu)
    red=next(b.appearance for b in old.component.bRepBodies if b.name=='Body1 (8)')
    add(cyl(face,ex,UE,3,4.5,60),'ROUGH e-stop collar 60 (should be yellow)',alu); add(cyl(face,ex,UE,4.5,22,28),'ROUGH e-stop neck',black)
    add(cyl(face,ex,UE,22,36,40),'ROUGH e-stop mushroom 40 (E08)',red); add(cyl(face,ex,UE,-55,3,22),'ROUGH e-stop body',black)
    for zc in (650,840): add(T.createBox(adsk.core.OrientedBoundingBox3D.create(P(33.6,-10.15,zc/10),V(1,0,0),V(0,1,0),2.0,.3,3)),'Console strap to front post',white)
    # keyboard
    k=KB; u0=(shelf[3]-k['d'])/2; add(box(shelf,xc-k['w']/2,xc+k['w']/2,u0,u0+k['d'],0,k['h']),'Keyboard 220x118x16 (Adafruit 857)',black)
    nx,ny=12,5; px=(k['w']-9)/nx; py=(k['d']-9)/ny
    for i in range(nx):
        for j in range(ny): add(box(shelf,xc-k['w']/2+6+i*px,xc-k['w']/2+3+(i+1)*px,u0+6+j*py,u0+3+(j+1)*py,k['h'],k['h']+2.5),'key',white)
    print('face tilt %.1f deg, shelf tilt %.1f deg, length %.0f; sticks out %.0f; yellow %s'%(math.degrees(math.atan2(face[1][0],face[1][1])),math.degrees(math.atan2(shelf[1][1],shelf[1][0])),shelf[3],A[0],ye.name if ye else None))
