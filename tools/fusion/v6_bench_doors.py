"""Bench doors for the smaller-enclosure sketch (23 Dec 2026, not approved). Run inside Fusion after v6_small_enclosure_sketch.py. Re-runnable.
Two front doors (electronics) and one side door (sump): 18 mm ply, inset flush, on 35 mm cup cabinet hinges (inset, full-cranked), two per door.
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
    # front pair, between the legs (X -337..522) and between the lower shelf and the front apron
    z0,z1=-589.,-53.
    for x0,x1,h,n in((-335.,91.,-1,'L'),(94.,520.,1,'R')):
        d=box(x0,x1,-100,-100+T18,z0,z1); e=x0 if h<0 else x1; xc=e-h*(B+17.5)
        for z in zc(z0,z1):
            T.booleanOperation(d,rod((xc,-100+T18-13,z),(xc,-100+T18+1,z),35),BT.DifferenceBooleanType)
            add(D,box(*sorted((e+h*GAP,e+h*GAP-h*42)),-100+T18,-100+T18+ARM,z-26,z+26),'KEEP-OUT hinge '+n,black,False)
        add(D,d,'Electronics door %s, 18 mm ply 426x536, inset'%n,ply)
        t=T.copy(p0); m=adsk.core.Matrix3D.create(); m.setToRotation(-math.pi/2,V(0,0,1),P(0,0,0)); m.translation=V((63 if h<0 else 122)/10,-10,-16); T.transform(t,m); add(D,t,'Pull '+n,black)
    # side: one 12 mm panel with a window, door in the window, hinged on the rear leg's front face (Y 709)
    y0,y1,w0,w1=160.,709.,-609.,-51.
    s=box(598,610,-100,810,-681,38); T.booleanOperation(s,box(590,620,y0,y1,w0,w1),BT.DifferenceBooleanType); add(K,s,'Bench Side Panel R (12mm Ply, one piece, window 549x558)',ply)
    d=box(610-T18,610,y0+GAP,y1-GAP,w0+GAP,w1-GAP); yc=y1-GAP-B-17.5
    for z in zc(w0+GAP,w1-GAP):
        T.booleanOperation(d,rod((610-T18-1,yc,z),(610-T18+13,yc,z),35),BT.DifferenceBooleanType); add(D,box(610-T18-ARM,610-T18,y1-42,y1,z-26,z+26),'KEEP-OUT hinge side',black,False)
    add(D,d,'Sump door, 18 mm ply 545x554, inset',ply); t=T.copy(p0); m=adsk.core.Matrix3D.create(); m.translation=V(61,18.5,-32/1.); T.transform(t,m); add(D,t,'Pull side',black)
    # door stops, a post at the side door's free edge, and the partition carried out to the side panel (it stopped at the leg line, leaving a wet to dry gap)
    names=('Door stop','Side door post','Partition end')
    for b in list(K.bRepBodies):
        if b.name.startswith(names): b.deleteMe()
    add(K,box(42,143,-100+T18,-100+T18+18,-69,-51),'Door stop front, 18x18',pine)
    add(K,box(560,598,85,148,w0,w1),'Side door post 38x63 CLS',pine)
    q=box(522,598,148,160,-591,38); T.booleanOperation(q,box(560,598,140,170,-51,40),BT.DifferenceBooleanType); add(K,q,'Partition end (12mm Sealed Ply)',ply)
    add(K,box(574,592,160,178,w0,w1),'Door stop side, 18x18',pine)
    # mini PC 15 back, clear of the thicker doors
    for b in list(EL.bRepBodies):
        if 'Mini-PC' in b.name and b.boundingBox.minPoint.y<-7.9:
            t=T.copy(b); m=adsk.core.Matrix3D.create(); m.translation=V(0,1.5,0); T.transform(t,m); a,n=b.appearance,b.name; b.deleteMe(); add(EL,t,n,a)
    print([b.name for b in D.bRepBodies])
