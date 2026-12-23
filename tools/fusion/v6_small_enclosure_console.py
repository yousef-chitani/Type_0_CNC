"""Concept sketch: sloped HMI console A (23 Dec 2026, not approved). Run inside Fusion AFTER v6_small_enclosure_sketch.py,
with that unsaved sketch document active. Screen, keyboard, knobs and hold button are ROUGH sizes until real parts are picked;
the isolator and the switch plate (e-stop, buttons, VFD keypad) are the real bodies from Type_0_v6. Re-runnable."""
import adsk.core, adsk.fusion, math
# mm. p = distance out from the bay front (Y = -100)
X0,X1=350.5,604.5                      # 254 wide: fits the 256 bed of the P1S
A=(212.,110.); E=(95.,178.); TOP=(40.,880.); ZB=80.; W=3.
SCREEN=dict(w=225.,h=375.,d=15.,aw=194.,ah=345.,u=275.)   # rough 15.6 in portrait
KB=dict(w=245.,d=120.,h=8.)                               # rough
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
    glass=box(face,xc-s['w']/2,xc+s['w']/2,s['u'],s['u']+s['h'],-s['d'],0); add(glass,'ROUGH 15.6in touch monitor 225x375x15',black)
    b=(s['h']-s['ah'])/2; add(box(face,xc-s['aw']/2,xc+s['aw']/2,s['u']+b,s['u']+b+s['ah'],0,.6),'ROUGH active area 194x345',blue)
    # control plate, 3 thick, on the face
    plate=box(face,xc-122,xc+122,10,255,0,3)
    U1,U2=185.,65.
    holes=[box(face,427,583,U1-43,U1+43,-9,9),box(face,364.5,419.5,U1-39,U1+39,-9,9)]
    kn=[xc-20,xc+60]; hx=xc-90
    holes+=[cyl(face,x,U2,-9,9,10) for x in kn]+[cyl(face,hx,U2,-9,9,22.5)]
    for h in holes+cuts: T.booleanOperation(shell,h,BT.DifferenceBooleanType)
    for h in holes: T.booleanOperation(plate,h,BT.DifferenceBooleanType)
    add(shell,'Console shell, printed, 254 wide, 3 mm wall',white); add(plate,'Control plate 244x245x3',black)
    # real parts: old mounting plane y=-104, centre height zc -> plate surface at U1
    def place(sel,zc,dx,yref):
        f=face; Yv=(-f[2][0],-f[2][1]); Zv=f[1]; q=pt(f,U1,3)
        org=(q[0]-yref*Yv[0]-zc*Zv[0],q[1]-yref*Yv[1]-zc*Zv[1])
        M=adsk.core.Matrix3D.create(); M.setWithCoordinateSystem(P(dx/10,org[0]/10,org[1]/10),V(1,0,0),V(0,*Yv),V(0,*Zv)); n=0
        for b in old.component.bRepBodies:
            q=b.boundingBox; x=q.minPoint.x*10
            if b.name.startswith(('Body',)) and sel(x):
                t=T.copy(b); T.transform(t,M); add(t,b.name,b.appearance); n+=1
        return n
    print('real bodies: isolator',place(lambda x:x<414,172,11,-103),'switch plate',place(lambda x:x>=414,172,5,-98))
    for x,n in zip(kn,('feed','spindle')):
        add(cyl(face,x,U2,3,6,44),'ROUGH %s override dial'%n,alu); add(cyl(face,x,U2,6,24,32,28),'ROUGH %s override knob'%n,black)
        add(cyl(face,x,U2,-30,3,9.5),'ROUGH encoder body',alu)
    add(cyl(face,hx,U2,3,6,29),'ROUGH hold button ring',alu); add(cyl(face,hx,U2,6,11,23),'ROUGH hold button',ye or alu); add(cyl(face,hx,U2,-45,3,22),'ROUGH hold button body',black)
    # keyboard
    k=KB; u0=(shelf[3]-k['d'])/2; add(box(shelf,xc-k['w']/2,xc+k['w']/2,u0,u0+k['d'],0,k['h']),'ROUGH keyboard 245x120x8',black)
    nx,ny=12,5; px=(k['w']-9)/nx; py=(k['d']-9)/ny
    for i in range(nx):
        for j in range(ny): add(box(shelf,xc-k['w']/2+6+i*px,xc-k['w']/2+3+(i+1)*px,u0+6+j*py,u0+3+(j+1)*py,k['h'],k['h']+2.5),'key',white)
    print('face tilt %.1f deg, shelf tilt %.1f deg, length %.0f; sticks out %.0f; yellow %s'%(math.degrees(math.atan2(face[1][0],face[1][1])),math.degrees(math.atan2(shelf[1][1],shelf[1][0])),shelf[3],A[0],ye.name if ye else None))
