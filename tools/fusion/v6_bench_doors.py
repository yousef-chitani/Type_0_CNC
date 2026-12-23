"""Bench doors for the smaller-enclosure sketch (23 Dec 2026, not approved). Run inside Fusion after v6_small_enclosure_sketch.py. Re-runnable.
The owner has no jigsaw or circular saw: every sheet part is a plain rectangle (at least 500 x 230, the shop's minimum), timber is cut to length, and all openings are drilled holes.
Two front doors (electronics) and one side door (sump): 18 mm ply, inset flush in the timber frame, on 35 mm cup cabinet hinges (inset, full-cranked), two per door.
Hinge positions: Blum CLIP top BLUMOTION 110, inset, frameless, plate height 0 (Blum placement sheet): bore 35 x 13 deep, boring distance 5,
reveal 2, plate screw line door thickness + 38.5 from the front, arm 68 behind the door. No hinge STEP: only the bores and a hidden KEEP-OUT box are drawn."""
import adsk.core, adsk.fusion, math
T18=18.; B=5.; GAP=2.; ARM=68.; ZH=90.      # door thickness, boring distance, gap, arm length, hinge centre from the door's ends
def run(_c):
    app=adsk.core.Application.get(); assert app.activeDocument.name.startswith('Untitled'); root=adsk.fusion.Design.cast(app.activeProduct).rootComponent
    T=adsk.fusion.TemporaryBRepManager.get(); BT=adsk.fusion.BooleanTypes; V=adsk.core.Vector3D.create; P=lambda x,y,z:adsk.core.Point3D.create(x/10,y/10,z/10)
    comp=lambda k:next(o.component for o in root.occurrences if o.component.name.startswith(k)); D=comp('Doors'); K=comp('Bench'); EL=comp('Electronics')
    def box(x0,x1,y0,y1,z0,z1): return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),V(1,0,0),V(0,1,0),(x1-x0)/10,(y1-y0)/10,(z1-z0)/10))
    def rod(a,b,d): return T.createCylinderOrCone(P(*a),d/20,P(*b),d/20)
    ply=next(b.appearance for b in K.bRepBodies if 'Lower Shelf' in b.name); pull=next(b for b in D.bRepBodies if 'Pull' in b.name); black=pull.appearance; pine=next(b.appearance for b in K.bRepBodies if 'Front Apron' in b.name)
    pb=pull.boundingBox; p0=T.copy(pull); mv=adsk.core.Matrix3D.create(); mv.translation=V(-pb.minPoint.x,-(pb.minPoint.y+pb.maxPoint.y)/2,-(pb.minPoint.z+pb.maxPoint.z)/2); T.transform(p0,mv)      # pull: base on X 0, sticks out +X
    for b in list(D.bRepBodies):
        if not b.name.startswith('ACP'): b.deleteMe()
    for b in list(K.bRepBodies):
        if 'Side Panel R' in b.name or b.name.startswith('Door '): b.deleteMe()
    def add(c,t,n,a,on=True): b=c.bRepBodies.add(t); b.name=n; b.appearance=a; b.isLightBulbOn=on; return b
    zc=lambda z0,z1:(z0+ZH,z1-ZH)
    # right side frame 12 out, so timber and doors are flush with the table edge (X 610), like the front: no plywood side panel, no window to cut
    def redo(pre,t,name=None):
        b=next(b for b in K.bRepBodies if b.name.startswith(pre)); n,ap,on=name or b.name,b.appearance,b.isLightBulbOn; b.deleteMe(); add(K,t,n,ap,on)
    for b in list(K.bRepBodies):
        if b.name.startswith(('Leg R','T02 Foot R','Side Apron R','Side Rail R')) and (b.boundingBox.minPoint.x<52.3 if 'Leg' in b.name else b.boundingBox.minPoint.x<54 if 'Foot' in b.name else b.boundingBox.minPoint.x<56.5):
            t=T.copy(b); m=adsk.core.Matrix3D.create(); m.translation=V(1.2,0,0); T.transform(t,m); a_,n=b.appearance,b.name; b.deleteMe(); add(K,t,n,a_)
    XR=534.; redo('Front Apron',box(-337,XR,-100,-62,-51,38)); redo('Front Rail',box(-337,XR,-100,-62,-672,-609)); redo('Rear Apron',box(-337,XR,760,798,-51,38)); redo('Rear Rail',box(-337,XR,760,798,-672,-609))
    redo('Lower Shelf',box(-337,XR,-100,798,-609,-591)); redo('Bench Back',box(-413,610,798,810,-681,38))
    for b in list(K.bRepBodies):
        if b.name.startswith(('Partition','Side door','Side infill','Door stop')): b.deleteMe()
    redo('Watertight',box(-337,572,148,160,-591,-51),'Watertight Cross-Partition 909x540 (12mm Sealed Ply)')      # stops under the joists; 38x89 blocks fill between them
    for x0,x1 in((-261,327),(403,572)): add(K,box(x0,x1,135,173,-51,38),'Partition block 38x89 CLS, %d long'%(x1-x0),pine)
    for y in(-11,78): add(K,box(572,610,y,y+89,-609,-51),'Side infill 38x89 CLS, 558 long',pine)
    # table top: the cable slot becomes three holes from the same 65 mm hole saw as the drain
    for i,(z0,z1) in enumerate(((38,56),(56,74))):
        t=box(-425,610,-100,810,z0,z1); [T.booleanOperation(t,rod((x,y,z0-1),(x,y,z1+1),65),BT.DifferenceBooleanType) for x,y in((0,660),(440,28),(440,110),(515,69))]; redo('Top layer %d'%(i+1),t)
    # front pair, between the legs (X -337..534) and between the lower shelf and the front apron
    z0,z1=-589.,-53.
    for x0,x1,h,n in((-335.,97.,-1,'L'),(100.,532.,1,'R')):
        d=box(x0,x1,-100,-100+T18,z0,z1); e=x0 if h<0 else x1; xc=e-h*(B+17.5)
        for z in zc(z0,z1):
            T.booleanOperation(d,rod((xc,-100+T18-13,z),(xc,-100+T18+1,z),35),BT.DifferenceBooleanType)
            add(D,box(*sorted((e+h*GAP,e+h*GAP-h*42)),-100+T18,-100+T18+ARM,z-26,z+26),'KEEP-OUT hinge '+n,black,False)
        add(D,d,'Electronics door %s, 18 mm ply 432x536, inset'%n,ply)
        t=T.copy(p0); m=adsk.core.Matrix3D.create(); m.setToRotation(-math.pi/2,V(0,0,1),P(0,0,0)); m.translation=V((69 if h<0 else 128)/10,-10,-16); T.transform(t,m); add(D,t,'Pull '+n,black)
    # sump door between the infill (Y 167) and the rear leg (Y 709), hinged on the leg
    y0,y1,w0,w1=167.,709.,-609.,-51.
    d=box(610-T18,610,y0+GAP,y1-GAP,w0+GAP,w1-GAP); yc=y1-GAP-B-17.5
    for z in zc(w0+GAP,w1-GAP):
        T.booleanOperation(d,rod((610-T18-1,yc,z),(610-T18+13,yc,z),35),BT.DifferenceBooleanType); add(D,box(610-T18-ARM,610-T18,y1-42,y1,z-26,z+26),'KEEP-OUT hinge side',black,False)
    add(D,d,'Sump door, 18 mm ply 538x554, inset',ply); t=T.copy(p0); m=adsk.core.Matrix3D.create(); m.translation=V(61,19.5,-32); T.transform(t,m); add(D,t,'Pull side',black)
    add(K,box(48,149,-100+T18,-100+T18+18,-69,-51),'Door stop front, 18x18',pine); add(K,box(574,592,167,185,w0,w1),'Door stop side, 18x18',pine)
    # sump turned 90 degrees: its 400 side faces the 542 door; the baffles move so drain and filter sock stay in the first chamber
    C=comp('Coolant')
    def put(pre,x0,y0,turn):
        b=next(b for b in C.bRepBodies if b.name.startswith(pre)); t=T.copy(b); q=b.boundingBox
        if turn and (q.maxPoint.y-q.minPoint.y>q.maxPoint.x-q.minPoint.x)==(not pre.startswith('Sump Baffle')): m=adsk.core.Matrix3D.create(); m.setToRotation(-math.pi/2,V(0,0,1),P(0,0,0)); T.transform(t,m)
        q=t.boundingBox; m=adsk.core.Matrix3D.create(); m.translation=V(x0/10-q.minPoint.x,y0/10-q.minPoint.y,0); T.transform(t,m); n,ap=b.name,b.appearance; b.deleteMe(); add(C,t,n,ap)
    put('Euro-Box',-335.,320.,True); put('Sump Baffle 1',-67.,326.,True); put('Sump Baffle 2',-192.,326.,True); put('Stage 3',-328.,455.,False); put('S05',268.,330.,False)
    # mini PC 15 back, clear of the thicker doors
    for b in list(EL.bRepBodies):
        if 'Mini-PC' in b.name and b.boundingBox.minPoint.y<-7.9:
            t=T.copy(b); m=adsk.core.Matrix3D.create(); m.translation=V(0,1.5,0); T.transform(t,m); a,n=b.appearance,b.name; b.deleteMe(); add(EL,t,n,a)
    print([b.name for b in D.bRepBodies])
