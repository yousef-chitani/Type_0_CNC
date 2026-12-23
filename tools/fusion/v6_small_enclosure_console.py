"""Monitor, arm, keycaps and the control panel. The keyboard's housing, base and mount are in v6_keyboard_parts.py: run that next.
The control panel and the arm's ply plate screw to the BACK of the two bay posts (door hinges are on the front).
Concept sketch: HMI console (23 Dec 2026, not approved). Run inside Fusion AFTER v6_small_enclosure_sketch.py,
with that unsaved sketch document active. One flat control panel (e-stop, reset, stop, isolator), a custom 12 x 5 key board (three
identical 4 x 5 boards, each under 100 x 100 for JLCPCB's cheap size) (tools/pcb/keyboard_board.py)
and two encoders above it, and the owner's 27in monitor on a monTEK wall arm (Amazon B0F83KS32C, shape scaled off the seller's side view: 21.8 in reach); a touchscreen can replace the monitor later. The isolator, the two 22 mm
buttons and the monitor are the bodies from Type_0_v6; e-stop and encoders are ROUGH.
Keys: XDA caps 18.1 x 9.3 (seller's size; 14 mm top is an estimate) in the colours of the 9009 set; legends are a first layout. Arm sizes are +/- a few mm. Re-runnable."""
import adsk.core, adsk.fusion, math
# mm. p = distance out from the bay front (Y = -100)
X0,X1=345.5,599.5                      # 254 wide: fits the 256 bed of the P1S
E=(-25.,74.); TOP=(-25.,297.)             # control panel: rear face Y -75, front Y -80 (back of the 2020 posts)
BACK=(-252.,338.); TILT=30.; TL=112.; TW=342.4   # keyboard: top rear edge (Y, Z), slope, depth, width. Same numbers in v6_keyboard_parts.py
PITCH,NX,NY=19.05,12,5                 # key grid
MC=(451.,-207.,662.)                   # 27in monitor: centre x, back plane y, centre z, in the drawn arm position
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
    face=frame(E,TOP); ta=math.radians(TILT); shelf=frame((-100-BACK[0]+TL*math.cos(ta),BACK[1]-TL*math.sin(ta)),(-100-BACK[0],BACK[1]))
    def pt(f,u,n): o0,uu,nn,_=f; return (o0[0]+uu[0]*u+nn[0]*n,o0[1]+uu[1]*u+nn[1]*n)
    def abox(x0,x1,y0,y1,z0,z1): return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/20,(y0+y1)/20,(z0+z1)/20),V(1,0,0),V(0,1,0),(x1-x0)/10,(y1-y0)/10,(z1-z0)/10))
    def box(f,x0,x1,u0,u1,n0,n1):
        y,z=pt(f,(u0+u1)/2,(n0+n1)/2)
        return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/20,y/10,z/10),V(1,0,0),V(0,f[1][0],f[1][1]),(x1-x0)/10,(u1-u0)/10,(n1-n0)/10))
    def cyl(f,x,u,n0,n1,d,d2=None):
        a,b=pt(f,u,n0),pt(f,u,n1); return T.createCylinderOrCone(P(x/10,a[0]/10,a[1]/10),d/20,P(x/10,b[0]/10,b[1]/10),(d2 or d)/20)
    U=48.; PT=5.
    # one flat control panel: 5 mm black acrylic, laser cut, M5 into the back slots of both posts
    plate=box(face,326,610,1,223,0,PT)
    XG,XR,XI=429.,429.,488.5; UG,UR=71.,25.; XE,ZE=-375.,380.     # green reset over red stop, isolator: centred between the posts (X 467.5). E-stop: front left cheek, 1091 above the floor (owner, 23 Dec 2026)
    holes=[cyl(face,XG,UG,-9,9,22.3),cyl(face,XR,UR,-9,9,22.3),cyl(face,XI,U,-9,9,22)]+[cyl(face,XI+i*18,U+j*18,-9,9,3.5) for i in(-1,1) for j in(-1,1)]+[cyl(face,x,z-74,-9,9,5.5) for x in(335,600) for z in(90,185,280)]
    for h in holes: T.booleanOperation(plate,h,BT.DifferenceBooleanType)
    # real parts: panel rear face <- plane yr (rear group), panel front face <- plane yf (front group)
    def place(sel,xo,zo,X,yf,yr,rear,U=U):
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
    ng=place(lambda v:small(v) and v[0]>=460 and v[1]<=508 and v[5]<=168.5 and v[4]>=137,486.5,153.,XG,-103.9,-99.5,lambda v:v[2]>=-99.8,UG)
    nr=place(lambda v:small(v) and v[0]>=470 and v[1]<=503 and v[4]>=170,486.5,191.,XR,-103.9,-99.5,lambda v:v[2]>=-99.8,UR)
    add(plate,'Control panel 284x222x5, one piece',black)
    # e-stop flush in the 4 mm cheek left of the doors (front face Y -100); sizes behind it from the real 22 mm buttons
    ey=lambda y0,y1,d: T.createCylinderOrCone(P(XE/10,y0/10,ZE/10),d/20,P(XE/10,y1/10,ZE/10),d/20)
    ec=next(o for o in root.occurrences if o.component.name.startswith('Enclosure')).component; ch=next(b for b in ec.bRepBodies if b.name.startswith('ACP Left Bay Front Cheek'))
    if ch.faces.count==6: t=T.copy(ch); T.booleanOperation(t,ey(-110,-90,22.3),BT.DifferenceBooleanType); n_,a_=ch.name,ch.appearance; ch.deleteMe(); nb=ec.bRepBodies.add(t); nb.name=n_; nb.appearance=a_
    b_=ey(-100,-91,22); T.booleanOperation(b_,abox(XE-20,XE+20,-91,-65,ZE-20,ZE+20),BT.UnionBooleanType)
    for t,n_,a_ in((ey(-101.5,-100,60),'collar 60',yellow),(ey(-119,-101.5,28),'neck',black),(ey(-133,-119,40),'mushroom 40 (E08)',red),(b_,'body, 40 square contact blocks',black)): add(t,'ROUGH e-stop '+n_,a_)
    # custom keyboard, let into the shelf
    kw,kd=NX*PITCH,NY*PITCH; u0=8.4; x0=MC[0]-TW/2+8.4
    def paint(n,rgb,src=black):
        a=des.appearances.itemByName(n) or des.appearances.addByCopy(src,n)
        for q in a.appearanceProperties:
            if q.objectType==adsk.core.ColorProperty.classType() and q.name in('Color','Image','Glossy Color','Base Color') and not q.isReadOnly:
                try: q.value=adsk.core.Color.create(*rgb,255)
                except Exception: pass
        return a
    CAP={k:paint('Keycap '+k,v) for k,v in dict(cream=(240,234,214),grey=(190,183,166),yellow=(246,178,62),green=(140,186,172),pink=(232,122,130)).items()}
    ROWS=[['Z','X','C','V','B','N','M','P','.','PgDn','\u2193','Ctrl'],['A','S','D','F','G','H','J','K','L','\u2190','Fn','\u2192'],['Q','W','E','R','T','Y','U','I','O','PgUp','\u2191','Home'],
          ['1','2','3','4','5','6','7','8','9','0','-','='],['Esc','Esc','Esc','F1','F2','F3','F4','F5','F6','F7','Delete','End']]
    ON=adsk.core.Matrix3D.create(); o0=pt(shelf,0,0); ON.setWithCoordinateSystem(P(0,o0[0]/10,o0[1]/10),V(1,0,0),V(0,*shelf[1]),V(0,*shelf[2]))   # flat XY -> shelf surface
    ex_=c.features.extrudeFeatures; NB=adsk.fusion.FeatureOperations.NewBodyFeatureOperation; VI=adsk.core.ValueInput
    sk=c.sketches.add(c.xYConstructionPlane); sk.sketchCurves.sketchLines.addTwoPointRectangle(P(-.905,-.905,0),P(.905,.905,0))
    i_=ex_.createInput(sk.profiles.item(0),NB); i_.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI.createByReal(.93)),adsk.fusion.ExtentDirections.PositiveExtentDirection,VI.createByString('-12.4 deg'))
    cap=ex_.add(i_).bodies.item(0); fl=c.features.filletFeatures
    for test,rad in ((lambda e:abs(e.startVertex.geometry.z-e.endVertex.geometry.z)>.5,.28),(lambda e:min(e.boundingBox.minPoint.z,e.boundingBox.maxPoint.z)>.9,.08)):
        ec=adsk.core.ObjectCollection.create(); [ec.add(e) for e in cap.edges if test(e)]; fi=fl.createInput(); fi.addConstantRadiusEdgeSet(ec,VI.createByReal(rad),True); fl.add(fi)
    q=cap.boundingBox; print('cap %.1f wide %.1f high'%((q.maxPoint.x-q.minPoint.x)*10,(q.maxPoint.z-q.minPoint.z)*10)); cap0=T.copy(cap); cap.deleteMe(); sk.deleteMe()
    sk=c.sketches.add(c.xYConstructionPlane); sk.sketchCurves.sketchLines.addTwoPointRectangle(P(-.765,-.765,0),P(.765,.765,0))      # hollow, 1.4 wall, with the stem socket
    i_=ex_.createInput(sk.profiles.item(0),NB); i_.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI.createByReal(.76)),adsk.fusion.ExtentDirections.PositiveExtentDirection,VI.createByString('-12.4 deg'))
    b_=ex_.add(i_).bodies.item(0); inn=T.copy(b_); b_.deleteMe(); sk.deleteMe(); T.booleanOperation(cap0,inn,BT.DifferenceBooleanType)
    sk=c.sketches.add(c.xYConstructionPlane); sk.isComputeDeferred=True
    for j,row in enumerate(ROWS):
        for i,leg in enumerate(row):
            cx,cu=x0+(i+.5)*PITCH,u0+(j+.5)*PITCH; t=T.copy(cap0); m=adsk.core.Matrix3D.create(); m.translation=V(cx/10,cu/10,.3); T.transform(t,m); T.transform(t,ON)
            kind={0:'green',1:'yellow',2:'pink'}[i] if j==4 and i<3 else 'grey' if (j<3 and i>8) or (j==4 and i>8) else 'cream'
            add(t,'XDA key '+leg,CAP[kind])
            h=.42 if len(leg)==1 else .26 if len(leg)<4 else .2
            ti=sk.sketchTexts.createInput2(leg,h); ti.setAsMultiLine(P((cx-6.3)/10,(cu-6.3)/10,0),P((cx+6.3)/10,(cu+6.3)/10,0),adsk.core.HorizontalAlignments.CenterHorizontalAlignment,adsk.core.VerticalAlignments.MiddleVerticalAlignment,0); ti.fontName='Arial'; sk.sketchTexts.add(ti)
    sk.isComputeDeferred=False
    oc=adsk.core.ObjectCollection.create(); [oc.add(t) for t in sk.sketchTexts]
    i_=ex_.createInput(oc,NB); i_.setDistanceExtent(False,VI.createByReal(.012)); bs=[b for b in ex_.add(i_).bodies]; m=adsk.core.Matrix3D.create(); m.translation=V(0,0,1.228); one=None
    for b in bs:
        t=T.copy(b); T.transform(t,m); T.transform(t,ON); one=t if one is None else (T.booleanOperation(one,t,BT.UnionBooleanType) and one)
    for b in bs: b.deleteMe()
    sk.deleteMe(); add(one,'Key legends',black)
    # monitor for now: the owner's 27in on an arm, bolted to a 12 mm ply plate on the back of the bay posts
    m=adsk.core.Matrix3D.create(); m.translation=V((MC[0]-531)/10,(MC[1]+104)/10,(MC[2]-584)/10)
    for b in ob:
        if b.name.startswith(('27in','Bezel')): t=T.copy(b); T.transform(t,m); add(t,b.name,b.appearance)
    for b in list(next(o for o in root.occurrences if o.component.name.startswith('Doors')).component.bRepBodies):      # side door 12 shorter: the plates run to the post's outer face
        if b.name.startswith('ACP bay side door') and b.boundingBox.minPoint.y<-6.7:
            t=T.copy(b); T.booleanOperation(t,abox(600,615,-90,-66,0,600),BT.DifferenceBooleanType); on=b.isLightBulbOn; ap_=b.appearance; dc=b.parentComponent; b.deleteMe(); nb=dc.bRepBodies.add(t); nb.name='ACP bay side door 854x442'; nb.appearance=ap_; nb.isLightBulbOn=on
    ply=abox(326,610,-80,-68,298,519)
    rody=lambda x,z,d,y0=-101,y1=-50: T.createCylinderOrCone(P(x/10,y0/10,z/10),d/20,P(x/10,y1/10,z/10),d/20)
    for x in(335,600):
        for z in(312,408,505): T.booleanOperation(ply,rody(x,z,5.5),BT.DifferenceBooleanType)
    # monTEK arm. px,py are pixels of the seller's side view; K mm per pixel (21.8 in = 1185 px)
    K=554./1185
    satin=paint('Arm satin black',(84,84,87)); cover=paint('Arm cover charcoal',(112,113,116)); pin=white
    def side(px,ox,oy,w,rad):           # side profile, extruded w wide, edges rounded; local X along the link, Z up
        sk=c.sketches.add(c.xZConstructionPlane); L=sk.sketchCurves.sketchLines
        q=[sk.modelToSketchSpace(P((x-ox)*K/10,0,(oy-y)*K/10)) for x,y in px]
        for i in range(len(q)): L.addByTwoPoints(q[i],q[(i+1)%len(q)])
        e=c.features.extrudeFeatures; i=e.createInput(sk.profiles.item(0),adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        i.setSymmetricExtent(adsk.core.ValueInput.createByReal(w/10),True); bd=e.add(i).bodies.item(0)
        for rr in (rad,rad*.6,rad*.3):
            try:
                ec=adsk.core.ObjectCollection.create(); [ec.add(z) for z in bd.edges]
                fi=c.features.filletFeatures.createInput(); fi.addConstantRadiusEdgeSet(ec,adsk.core.ValueInput.createByReal(rr/10),False); c.features.filletFeatures.add(fi); break
            except Exception: rr=0
        print('  profile width',w,'edge radius',rr)
        t=T.copy(bd); bd.deleteMe(); sk.deleteMe(); return t
    def put(t,x,y,z,ang,tilt,n,ap_):
        ca,sa,ct,st=math.cos(ang),math.sin(ang),math.cos(tilt),math.sin(tilt)
        M=adsk.core.Matrix3D.create(); M.setWithCoordinateSystem(P(x/10,y/10,z/10),V(ca*ct,sa*ct,st),V(-sa,ca,0),V(-ca*st,-sa*st,ct)); T.transform(t,M); return add(t,n,ap_)
    def rod(p,q,d): return T.createCylinderOrCone(P(*[k/10 for k in p]),d/20,P(*[k/10 for k in q]),d/20)
    XW,ZP=559.,335.; WY=-80.            # wall plate centre, bottom and wall face: between the posts, on the ply
    zb=ZP+142*K; L1=317*K; zv=zb+363*K+41*K; La=497*K; st=(MC[2]-31*K-zv)/La; tilt=math.asin(st); L2=16*K+La*math.cos(tilt)+53*K; off=105*K
    J1=(XW,WY-94*K); J3=(MC[0],MC[1]+off); dx,dy=J3[0]-J1[0],J3[1]-J1[1]; d=math.hypot(dx,dy)
    cs=(d*d+L1*L1-L2*L2)/(2*d*L1); assert abs(cs)<=1,'monitor position out of the arm\'s reach'
    base=math.atan2(dy,dx); J2=min(((J1[0]+L1*math.cos(base+q*math.acos(cs)),J1[1]+L1*math.sin(base+q*math.acos(cs))) for q in(1,-1)),key=lambda j:j[1])
    a1=math.atan2(J2[1]-J1[1],J2[0]-J1[0]); a2=math.atan2(J3[1]-J2[1],J3[0]-J2[0]); y0=WY-27*K; H=335*K
    wp=abox(XW-30,XW+30,y0,WY,ZP+30,ZP+H-30); T.booleanOperation(wp,abox(XW-12,XW+12,y0,WY,ZP,ZP+H),BT.UnionBooleanType)
    for sx in(-1,1):
        for zc in(ZP+18,ZP+H-18): T.booleanOperation(wp,rod((XW+sx*12,y0,zc),(XW+sx*12,WY,zc),36),BT.UnionBooleanType); T.booleanOperation(wp,abox(XW-30,XW+30,y0,WY,ZP+18,ZP+H-18),BT.UnionBooleanType)
    for zc in(ZP+16.5,ZP+H-16.5): T.booleanOperation(wp,rod((XW,y0-1,zc),(XW,WY+1,zc),6.5),BT.DifferenceBooleanType); T.booleanOperation(wp,rod((XW,y0-1,zc),(XW,y0+5,zc),14),BT.DifferenceBooleanType)
    T.booleanOperation(wp,abox(XW-19,XW+19,J1[1],y0+1,zb-70*K,zb),BT.UnionBooleanType); T.booleanOperation(wp,rod((*J1,zb-70*K),(*J1,zb),39),BT.UnionBooleanType)
    add(wp,'monTEK arm wall plate 60x157',satin)
    for zc in(ZP+16.5,ZP+H-16.5): T.booleanOperation(ply,rody(XW,zc,6.5),BT.DifferenceBooleanType)
    add(ply,'Arm mounting plate, 12 mm ply 284x221',white)
    put(side([(133,896),(133,820),(152,780),(450,590),(450,537),(528,537),(528,600),(505,640),(235,835),(212,860),(212,896)],172,898,36,7),*J1,zb,a1,0,'monTEK arm lower link',satin)
    z2=zb+363*K
    put(side([(450,534),(455,490),(480,440),(520,425),(548,440),(572,528),(528,534)],489,535,36,5),*J2,z2,a2,0,'monTEK arm elbow head',satin)
    u=(math.cos(a2),math.sin(a2)); p1=(J2[0]+16*K*u[0],J2[1]+16*K*u[1]); p2=(p1[0]+La*math.cos(tilt)*u[0],p1[1]+La*math.cos(tilt)*u[1]); zq=zv+La*st
    put(side([(515,425),(1000,415),(975,505),(955,523),(560,525),(530,500)],505,494,44,5),*p1,zv,a2,tilt,'monTEK arm spring cover',cover)
    put(side([(585,528),(990,524),(960,545),(885,570),(715,570),(690,545),(610,550)],505,494,34,4),*p1,zv,a2,tilt,'monTEK arm lower cover',satin)
    put(side([(985,432),(1078,430),(1078,497),(1020,505),(985,510)],1002,494,30,3),*p2,zq,a2,0,'monTEK arm end block',satin)
    n=(-u[1],u[0]); add(rod((p2[0]-22.6*n[0],p2[1]-22.6*n[1],zq),(p2[0]+22.6*n[0],p2[1]+22.6*n[1],zq),12),'monTEK arm pivot pin',pin)
    add(rod((*J3,zq+0*K),(*J3,zq+70*K),16),'monTEK arm swivel pin',satin)
    yt=J3[1]-57*K; X,Z=MC[0],MC[2]
    add(abox(X-9,X+9,yt,J3[1],Z-10,Z+10),'monTEK arm swivel block',satin); add(rod((X-15,yt,Z),(X+15,yt,Z),27),'monTEK arm tilt joint',satin); add(abox(X-14,X+14,MC[1]+3,yt,Z-13,Z+13),'monTEK arm tilt bracket',satin)
    vp=abox(X-59,X+59,MC[1],MC[1]+3,Z-59,Z+59)
    for q in(-1,1):
        T.booleanOperation(vp,rod((X+q*78,MC[1]-1,Z),(X+q*78,MC[1]+4,Z),82),BT.DifferenceBooleanType); T.booleanOperation(vp,rod((X,MC[1]-1,Z+q*88),(X,MC[1]+4,Z+q*88),76),BT.DifferenceBooleanType)
        for q2 in(-1,1):
            for g in(37.5,50): T.booleanOperation(vp,rod((X+q*g,MC[1]-1,Z+q2*g),(X+q*g,MC[1]+4,Z+q2*g),5),BT.DifferenceBooleanType)
    add(vp,'monTEK arm VESA plate 75/100',cover); add(rod((X,MC[1]+8,Z+42),(X,MC[1]+8,Z+52),13),'monTEK arm plate thumbscrew',satin)
    print('arm: tilt %.0f deg, elbow at X %.0f Y %.0f, links %.0f and %.0f'%(math.degrees(tilt),*J2,L1,L2))
    print('bodies: isolator',ni,'green',ng,'red',nr,'')
