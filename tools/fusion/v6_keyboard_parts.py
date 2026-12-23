"""Keyboard assembly for the HMI, makeable parts (23 Dec 2026, not approved). Run inside Fusion AFTER v6_small_enclosure_console.py.
Fixed under the monitor. Parts: left housing (keys) and right housing (touchpad, knobs), both printed top face down on the P1S; touchpad clamp;
6 mm ply base (CREU); printed bracket; 2020 upright; 6 mm aluminium adapter on the arm's lower VESA bolts.
Local axes: X right, Y up the slope, Z out of the top face (0 = top face). Everything in mm. EXPORT=True writes STL, STEP and DXF.
Real sizes: key board (KiCad STEP), Pico (Raspberry Pi STEP), encoder (Bourns PEC11R drawing: 5 mm thread, 2 mm nut), PERIPAD-501 II 86 x 75 x 11 to 13
(sellers differ, corners and cable exit unknown: measure the real one before printing the right housing). Knobs are ROUGH."""
import adsk.core, adsk.fusion, math, os
EXPORT=True; REPO='D:/Repos/Type_0_CNC/'; OUT=REPO+'cad/v6/console/'
MC=(451.,-207.,662.); BACK=(-252.,338.); TILT=30.; D=112.; TW=342.4; WL=245.4; H=22.; BASE=6.; PITCH=19.05; K0=8.4
INS=[(x,y) for x in (4.4,84.6,160.8,241.,249.8,338.) for y in (4.4,107.6)]          # M3 heat-set inserts
PADX,PADY=(250.4,337.4),(8.5,84.5); ENC=[(274.,97.5),(314.,97.5)]; PICO=50.; KX=171.2; KN=[(KX+i*32,y) for i in(-1,1) for y in(68.,100.)]
def run(_c):
    app=adsk.core.Application.get(); des=adsk.fusion.Design.cast(app.activeProduct); root=des.rootComponent
    assert app.activeDocument.name.startswith('Untitled')
    occ={o.component.name:o for o in root.occurrences}; con=occ['Console A (sloped)'].component
    if 'Keyboard assembly' in occ: occ['Keyboard assembly'].deleteMe()
    T=adsk.fusion.TemporaryBRepManager.get(); P0=adsk.core.Point3D.create; V=adsk.core.Vector3D.create; BT=adsk.fusion.BooleanTypes; VI=adsk.core.ValueInput; NB=adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    P=lambda x,y,z:P0(x/10,y/10,z/10)
    o=root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); c=o.component; c.name='Keyboard assembly'
    def box(x0,x1,y0,y1,z0,z1): return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),V(1,0,0),V(0,1,0),(x1-x0)/10,(y1-y0)/10,(z1-z0)/10))
    def rod(p,q,d,d2=None): return T.createCylinderOrCone(P(*p),d/20,P(*q),(d2 or d)/20)
    def cz(x,y,z0,z1,d,d2=None): return rod((x,y,z0),(x,y,z1),d,d2)
    def sub(a,*b): [T.booleanOperation(a,t,BT.DifferenceBooleanType) for t in b]; return a
    def uni(a,*b): [T.booleanOperation(a,t,BT.UnionBooleanType) for t in b]; return a
    def rbox(x0,x1,y0,y1,z0,z1,left,right,r=5.,top=1.):       # box with rounded outer corners and a softened top edge
        t=box(x0,x1,y0,y1,z0,z1); b=c.bRepBodies.add(t); fl=c.features.filletFeatures
        def fil(sel,rad):
            ec=adsk.core.ObjectCollection.create(); [ec.add(e) for e in b.edges if sel(e)]; i=fl.createInput(); i.addConstantRadiusEdgeSet(ec,VI.createByReal(rad/10),True); fl.add(i)
        m=lambda e:((e.boundingBox.minPoint.x+e.boundingBox.maxPoint.x)*5,(e.boundingBox.maxPoint.z-e.boundingBox.minPoint.z)*10,(e.boundingBox.minPoint.z)*10)
        fil(lambda e:m(e)[1]>1 and ((left and abs(m(e)[0]-x0)<.01) or (right and abs(m(e)[0]-x1)<.01)),r)
        if top: fil(lambda e:m(e)[2]>z1-.01 and not ((not right and abs(m(e)[0]-x1)<.01) or (not left and abs(m(e)[0]-x0)<.01)),top)
        t=T.copy(b); b.deleteMe(); return t
    # ---- left housing: 60 switches clip into a 1.5 mm top stiffened by ribs between the columns
    keys=[(K0+(i+.5)*PITCH,K0+(j+.5)*PITCH) for i in range(12) for j in range(5)]
    L=rbox(0,WL,0,D,-H,0,True,False); sub(L,box(3,WL-3.5,3,D-3,-H-1,-2.5),box(K0,K0+12*PITCH,K0,K0+5*PITCH,-H,-1.5))
    uni(L,*[box(K0+k*PITCH-1.75,K0+k*PITCH+1.75,2.5,D-2.5,-3.9,-1.4) for k in range(1,12)]); sub(L,*[box(x-7,x+7,y-7,y+7,-5,1) for x,y in keys])
    uni(L,*[cz(x,y,-H,-1.4,8) for x,y in INS[:8]]); sub(L,*[cz(x,y,-H-1,-H+7,4.0) for x,y in INS[:8]])
    joint=[(y,-17.) for y in (30.,56.,82.)]
    jh=lambda d:[rod((WL-9,y,z),(WL+9,y,z),d) for y,z in joint]
    wire=lambda:rod((WL-9,97.5,-13),(WL+9,97.5,-13),9)
    sub(L,*jh(3.4),wire(),box(PICO-6.5,PICO+6.5,D-4,D+1,-21,-12))
    # ---- right housing: touchpad held up against a 1.5 mm lip, knobs behind it in a 2 mm top
    R=rbox(WL,TW,0,D,-H,0,False,True); px,py=PADX,PADY
    sub(R,box(*px,*py,-H-1,-1.5),box(px[0]+2,px[1]-2,py[0]+2,py[1]-2,-5,1),box(WL+3.5,TW-3,87,D-3,-H-1,-2.0))
    uni(R,*[cz(x,y,-H,-1.9,8) for x,y in INS[8:]]); sub(R,*[cz(x,y,-H-1,-H+7,4.0) for x,y in INS[8:]])
    sub(R,box(*px,*py,-H-1,-1.5),*jh(3.4),wire(),*[cz(x,y,-5,1,7.2) for x,y in ENC],box(288,300,84,88,-H-1,-10),box(290,298,D-4,D+1,-H-1,-12))
    # ---- touchpad clamp: sits on the base; 1.5 mm foam for a 13 mm pad, 3.5 mm for an 11 mm pad
    C=box(256,332,13,80,-19,-16); sub(C,box(272,316,28,65,-20,-15)); uni(C,*[box(x,x+10,y,y+10,-H,-18.5) for x in(256,322) for y in(13,70)])
    # ---- 6 mm ply base
    B=rbox(0,TW,0,D,-H-BASE,-H,True,True,5,0); csk=[(x,y,3.4) for x,y in INS]+[(x,y,4.5) for x,y in KN]+[(PICO+i*5.7,y,2.2) for i in(-1,1) for y in(58.5,105.5)]
    sub(B,*[cz(x,y,-H-BASE-1,-H+1,d) for x,y,d in csk])
    # ---- place in the machine: local -> world
    ta=math.radians(TILT); u=(math.cos(ta),math.sin(ta)); n=(-u[1],u[0]); O=(MC[0]-TW/2,BACK[0]-D*u[0],BACK[1]-D*u[1])
    M=adsk.core.Matrix3D.create(); M.setWithCoordinateSystem(P(*O),V(1,0,0),V(0,*u),V(0,*n)); W=lambda y,z:(O[1]+u[0]*y+n[0]*z,O[2]+u[1]*y+n[1]*z)
    ap=lambda k:next(b.appearance for b in con.bRepBodies if b.name.startswith(k)); white,black,alu=ap('Arm mounting'),ap('Arm mounting'),None
    white=next(b.appearance for b in occ['Enclosure (smaller)'].component.bRepBodies if b.name.startswith('ACP bay roof')); black=ap('Control panel'); mon=occ['Monitor and controls'].component
    alu=next(b.appearance for b in mon.bRepBodies if b.name.startswith('VESA')); green=des.appearances.itemByName('Keycap green'); wood=ap('Arm mounting'); yel=des.appearances.itemByName('Keycap yellow'); milk=des.appearances.itemByName('Keycap cream')
    def add(t,nm,a,loc=True):
        if loc: t=T.copy(t); T.transform(t,M)
        b=c.bRepBodies.add(t); b.name=nm
        if a: b.appearance=a
        return b
    # ---- bracket (world): web under the keyboard, 12 mm seat for the top bolt, slot hugs the 2020, 4 x M4 through the base
    YU=MC[1]+9; X=MC[0]; sk=c.sketches.add(c.yZConstructionPlane); ln=sk.sketchCurves.sketchLines
    ZS=W(D+.6,-H-BASE)[1]; poly=[(YU+9,292),(YU+9,344),(YU-12,344),(YU-12,ZS),W(D+.6,-H-BASE),W(58,-H-BASE),W(58,-H-BASE-8),(YU,292)]; q=[sk.modelToSketchSpace(P(0,*p)) for p in poly]
    for i in range(len(q)): ln.addByTwoPoints(q[i],q[(i+1)%len(q)])
    e=c.features.extrudeFeatures; i=e.createInput(sk.profiles.item(0),NB); i.startExtent=adsk.fusion.OffsetStartDefinition.create(VI.createByReal((X-18)/10)); i.setDistanceExtent(False,VI.createByReal(3.6)); bb=e.add(i).bodies.item(0); G=T.copy(bb); bb.deleteMe(); sk.deleteMe(); bb=c.bRepBodies.add(G)
    ec=adsk.core.ObjectCollection.create(); [ec.add(k) for k in bb.edges if all(abs(q_.y*10-YU+12)<.01 and abs(q_.z*10-ZS)<.01 for q_ in(k.boundingBox.minPoint,k.boundingBox.maxPoint))]; assert ec.count==1
    fi=c.features.filletFeatures.createInput(); fi.addConstantRadiusEdgeSet(ec,VI.createByReal(1.),True); c.features.filletFeatures.add(fi); G=T.copy(bb); bb.deleteMe()       # R10 under the top bolt's 12 mm seat
    pad=rbox(KX-42,KX+42,58,D,-H-BASE-8,-H-BASE,True,True,6,0); T.transform(pad,M); uni(G,pad)
    sub(G,box(X-10.15,X+10.15,YU,YU+20,280,350))
    for z in(304,332): sub(G,rod((X,YU-90,z),(X,YU+1,z),5.5),rod((X,YU-90,z),(X,YU-12,z),10.5))
    for x,y in KN:
        h=cz(x,y,-H-BASE-9,-H-BASE+1,4.5); g=cz(x,y,-H-BASE-30,-H-BASE-8,9); T.transform(h,M); T.transform(g,M); sub(G,h,g)
    # ---- upright and adapter
    src=next(b for b in occ['Enclosure (smaller)'].component.bRepBodies if b.name=='2020 Vendor L820:3'); U=T.copy(src); mv=adsk.core.Matrix3D.create(); mv.translation=V((X-335)/10,(YU+100)/10,0); T.transform(U,mv); T.booleanOperation(U,box(X-11,X+11,YU-1,YU+21,292,634),BT.IntersectionBooleanType)
    A=box(X-60,X+60,YU-6,YU,572,634); sub(A,*[rod((X+k*50,YU-9,612),(X+k*50,YU+3,612),4.5) for k in(-1,1)])
    for z in(584,623): sub(A,rod((X,YU-9,z),(X,YU+3,z),5.5),rod((X,YU-6,z),(X,YU-3,z),10.5,5.0))
    made=[(L,'Left housing (keys), PETG',white),(R,'Right housing (touchpad, knobs), PETG',white),(C,'Touchpad clamp, PETG',black),(B,'Base 342.4x112x6 ply',wood)]
    [add(*m) for m in made]; add(G,'Bracket, PETG, printed on its side',black,False); add(U,'Upright 2020 L342',src.appearance,False); add(A,'Adapter 120x62x6 aluminium',alu,False)
    # ---- bought parts
    def step(path):
        before={x.entityToken for x in root.occurrences}; im=app.importManager; im.importToTarget(im.createSTEPImportOptions(path),root); new=[x for x in root.occurrences if x.entityToken not in before]; out=[]
        def walk(oc): 
            for b in oc.bRepBodies: out.append((T.copy(b),b.name,b.appearance))
            for k in oc.childOccurrences: walk(k)
        [walk(x) for x in new]; [x.deleteMe() for x in new]; return out
    def bb(l): 
        q=[t.boundingBox for t,_,_ in l]; return [f(getattr(getattr(k,m),a)*10 for k in q) for a in 'xyz' for f,m in((min,'minPoint'),(max,'maxPoint'))]
    pc=step(REPO+'cad/pcb/keyboard-4x5/type0-keys.step'); board=[max(pc,key=lambda t:(t[0].boundingBox.maxPoint.x-t[0].boundingBox.minPoint.x))]; q=bb(board); print('board STEP',[round(v,2) for v in q],'bodies',len(pc))
    for k in range(3):
        m=adsk.core.Matrix3D.create(); m.translation=V((K0+.25+k*4*PITCH-q[0])/10,(K0+.25-q[2])/10,(-5-q[5])/10)
        for t,nm,a in pc: t=T.copy(t); T.transform(t,m); add(t,'Key board %d: %s'%(k+1,nm),a)
    pi=step(REPO+'cad/vendor/raspberry_pi_pico_r3.step'); q=bb(pi); print('Pico STEP',[round(v,2) for v in q],'bodies',len(pi)); big=max(pi,key=lambda t:t[0].volume); w=bb([big]); print('Pico board',[round(v,2) for v in w])
    c.attributes.add('t','pico',str(q))
    for x,y in keys: add(uni(box(x-6.975,x+6.975,y-6.975,y+6.975,-5,0),box(x-7.8,x+7.8,y-7.8,y+7.8,0,1),box(x-6.4,x+6.4,y-6.4,y+6.4,1,6.2)),'MX switch housing (standard outline)',milk)
    PH=13.; add(box(px[0]+.5,px[1]-.5,py[0]+.5,py[1]-.5,-1.5-PH,-1.5),'PERIPAD-501 II 86x75x13 (seller sizes)',black)
    for x,y in ENC:
        add(uni(box(x-6.7,x+6.7,y-6.25,y+6.25,-8.5,-2),cz(x,y,-2,3,6.9),cz(x,y,3,13,6)),'Encoder PEC11R-4215K (body, thread, shaft)',alu); add(cz(x,y,.5,2.5,11.2),'Encoder nut',alu); add(sub(cz(x,y,4,17,15),cz(x,y,3,13,6)),'ROUGH knob 15',alu)
    # Pico: board flat on 3 mm spacers, USB to the rear wall
    lx,ly,lz=q[1]-q[0],q[3]-q[2],q[5]-q[4]; c.attributes.add('t','dims','%.1f %.1f %.1f'%(lx,ly,lz)); globals()['PI']=(pi,q,w)
    ax=lambda v:max(range(3),key=lambda k:v[2*k+1]-v[2*k]); thin=min(range(3),key=lambda k:w[2*k+1]-w[2*k]); lng=ax(w); oth=3-thin-lng
    usb='max' if q[2*lng+1]-w[2*lng+1]>.5 else 'min'; up='max' if (q[2*thin+1]-w[2*thin+1])>(w[2*thin]-q[2*thin]) else 'min'; ev=[V(1,0,0),V(0,1,0),V(0,0,1)]
    Yd=ev[lng].copy(); Yd.scaleBy(1 if usb=='max' else -1); Zd=ev[thin].copy(); Zd.scaleBy(1 if up=='max' else -1); Xd=Yd.crossProduct(Zd)
    cen=[0,0,0]; cen[lng]=w[2*lng+(usb=='max')]; cen[thin]=w[2*thin+(up=='min')]; cen[oth]=(w[2*oth]+w[2*oth+1])/2
    m=adsk.core.Matrix3D.create(); m.setToAlignCoordinateSystems(P(*cen),Xd,Yd,Zd,P(PICO,107.5,-H+3),V(1,0,0),V(0,1,0),V(0,0,1))
    for t,nm,a in pi: t=T.copy(t); T.transform(t,m); add(t,'Pico: '+nm,a)
    print('Pico: usb',usb,'top',up,'axes',lng,thin)
    vol=lambda t:t.volume; mass=dict(L=vol(L)*1.27,R=vol(R)*1.27,clamp=vol(C)*1.27,bracket=vol(G)*1.27,base=vol(B)*.68,upright=vol(U)*2.7,adapter=vol(A)*2.7); print('mass g (solid)',{k:round(v) for k,v in mass.items()},'sum',round(sum(mass.values())))
    for t,nm,_ in made+[(G,'Bracket',0)]: q=t.boundingBox; print('size',nm,[round((getattr(q.maxPoint,a)-getattr(q.minPoint,a))*10,1) for a in 'xyz'],'lumps',t.lumps.count)
    if EXPORT:
        em=des.exportManager; flip=adsk.core.Matrix3D.create(); flip.setToRotation(math.pi,V(1,0,0),P0(0,0,0)); side=adsk.core.Matrix3D.create(); side.setToRotation(-math.pi/2,V(0,1,0),P0(0,0,0))
        for t,f,mm in ((L,'keyboard-left-housing',flip),(R,'keyboard-right-housing',flip),(C,'keyboard-touchpad-clamp',flip),(G,'keyboard-bracket',side)):
            t=T.copy(t); T.transform(t,mm); g=t.boundingBox.minPoint; mv=adsk.core.Matrix3D.create(); mv.translation=V(-g.x,-g.y,-g.z); T.transform(t,mv); oc=root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); oc.component.name=f; bd=oc.component.bRepBodies.add(t); bd.name=f
            so=em.createSTLExportOptions(bd,OUT+f+'.stl'); so.meshRefinement=adsk.fusion.MeshRefinementSettings.MeshRefinementHigh; so.sendToPrintUtility=False; em.execute(so); em.execute(em.createSTEPExportOptions(OUT+f+'.step',oc.component)); oc.deleteMe()
        def dxf(f,w,h,r,holes,rect=()):
            g=['0','SECTION','2','ENTITIES']; Ln=lambda a,b:g.extend(['0','LINE','8','CUT','10','%.3f'%a[0],'20','%.3f'%a[1],'11','%.3f'%b[0],'21','%.3f'%b[1]])
            for a,b in (((r,0),(w-r,0)),((w,r),(w,h-r)),((w-r,h),(r,h)),((0,h-r),(0,r))): Ln(a,b)
            if r: [g.extend(['0','ARC','8','CUT','10','%.3f'%x,'20','%.3f'%y,'40','%.3f'%r,'50',str(a),'51',str(a+90)]) for x,y,a in((w-r,h-r,0),(r,h-r,90),(r,r,180),(w-r,r,270))]
            [g.extend(['0','CIRCLE','8','CUT','10','%.3f'%x,'20','%.3f'%y,'40','%.3f'%(d/2)]) for x,y,d in holes]; open(OUT+f,'w').write('\n'.join(g+['0','ENDSEC','0','EOF',''])) 
        dxf('keyboard-base-6mm-ply.dxf',TW,D,5,csk)
        XI,U_=524.3-326,47; dxf('control-panel-5mm-acrylic.dxf',284,222,0,[(x-326,u,22.3) for x,u in((408.3,47),(465.3,70),(465.3,24))]+[(XI,U_,22)]+[(XI+a*18,U_+b*18,3.5) for a in(-1,1) for b in(-1,1)]+[(x-326,z-75,5.5) for x in(335,600) for z in(90,185,280)])
