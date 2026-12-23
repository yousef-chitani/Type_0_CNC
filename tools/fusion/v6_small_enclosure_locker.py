"""Concept sketch: tool locker with a sloped lid over the low right bay (23 Dec 2026, not approved). Run inside Fusion AFTER
v6_small_enclosure_console.py, with that unsaved sketch document active. Re-runnable; hide or delete its component to undo."""
import adsk.core, adsk.fusion, math
OPEN=0   # 1 = drawn open
TH1=102.   # open position, degrees up from level: 12 past upright
def run(_c):
    app=adsk.core.Application.get(); des=adsk.fusion.Design.cast(app.activeProduct); root=des.rootComponent
    assert app.activeDocument.name.startswith('Untitled'); occ={o.component.name:o for o in root.occurrences}
    NAME='Tool locker (sloped lid)'
    if NAME in occ: occ[NAME].deleteMe()
    enc=occ['Enclosure (smaller)']; T=adsk.fusion.TemporaryBRepManager.get(); P=adsk.core.Point3D.create; V=adsk.core.Vector3D.create
    white=next(b.appearance for b in enc.component.bRepBodies if b.name.startswith('ACP bay roof'))
    black=next(b.appearance for b in enc.component.bRepBodies if b.name.startswith('Door Handle'))
    o=root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); o.component.name=NAME
    def add(t,n,a): b=o.component.bRepBodies.add(t); b.name=n; b.appearance=a
    # Hinges: the doors' own 38x30 hinge, one leaf in the slot on the right face of the top rail (X 345), the other under the lid.
    PX,PZ=349.5,894.; vx,vz=610-PX,PZ-540.5; TH0=-(math.degrees(math.atan2(vz,vx))+math.degrees(math.asin(4.5/math.hypot(vx,vz)))); TH=OPEN and TH1 or TH0
    fr=lambda t:((math.cos(math.radians(t)),math.sin(math.radians(t))),(-math.sin(math.radians(t)),math.cos(math.radians(t))))
    L=math.sqrt(vx*vx+vz*vz-4.5**2)
    def slab(s0,s1,y0,y1,h0,h1,t=TH0):                # s along the lid from the hinge pin, h out of its inner face
        u,n=fr(t); s,h=(s0+s1)/2,(h0+h1)/2+4.5
        return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((PX+u[0]*s+n[0]*h)/10,(y0+y1)/20,(PZ+u[1]*s+n[1]*h)/10),V(u[0],0,u[1]),V(0,1,0),(s1-s0)/10,(y1-y0)/10,(h1-h0)/10))
    lid=slab(3,L,-100,810,0,3,TH); u,n=fr(TH); HY=(60.,650.)
    for y in HY:
        for d in(-7,7): T.booleanOperation(lid,T.createCylinderOrCone(P((PX+u[0]*10+n[0]*3)/10,(y+d)/10,(PZ+u[1]*10+n[1]*3)/10),.275,P((PX+u[0]*10+n[0]*9)/10,(y+d)/10,(PZ+u[1]*10+n[1]*9)/10),.275),adsk.fusion.BooleanTypes.DifferenceBooleanType)
    add(lid,'Locker lid, 3 mm ACM, 910x%.0f'%(L-3),white); add(slab(L-70,L-55,285,425,3,28,TH),'Locker lid pull',black)
    src=next(b for b in enc.component.bRepBodies if b.name=='Hinge 2020 38x30 (Vendor Drawing):7'); pin=next(b for b in enc.component.bRepBodies if b.name=='Hinge 2020 38x30 (Vendor Drawing):7 (1)')
    BT=adsk.fusion.BooleanTypes; hb=lambda w0,w1,l0,l1:T.createBox(adsk.core.OrientedBoundingBox3D.create(P(32.5+(w0+w1)/20,-10.4,74.8+(l0+l1)/20),V(1,0,0),V(0,1,0),(w1-w0)/10,3,(l1-l0)/10))
    def leaf(side):                                   # split the flat hinge: own half plus own two of the four 7.5 mm knuckles
        t=T.copy(src); own=hb(-20,-5,-16,16) if side<0 else hb(5,20,-16,16)
        for k in range(4):                            # knuckles are round (8 mm) on the far side, as on the drawing
            if (k%2==0)!=(side<0): continue
            z0,z1=74.8+(-15+7.5*k)/10,74.8+(-7.5+7.5*k)/10
            T.booleanOperation(own,hb(*((-5,0) if side<0 else (0,5)),-15+7.5*k,-7.5+7.5*k),BT.UnionBooleanType); T.booleanOperation(own,T.createCylinderOrCone(P(32.5,-10.45,z0),.4,P(32.5,-10.45,z1),.4),BT.UnionBooleanType)
        T.booleanOperation(t,own,BT.IntersectionBooleanType); return t
    for y in HY:
        M=adsk.core.Matrix3D.create(); M.setToAlignCoordinateSystems(P(32.5,-10.45,74.8),V(1,0,0),V(0,-1,0),V(0,0,-1),P(PX/10,y/10,PZ/10),V(0,0,1),V(1,0,0),V(0,1,0))
        R=adsk.core.Matrix3D.create(); R.setToRotation(-math.radians(TH-90),V(0,1,0),P(PX/10,0,PZ/10))
        for t,nm in((leaf(-1),'Lid hinge 38x30, leaf on the rail'),(leaf(1),'Lid hinge 38x30, leaf on the lid'),(T.copy(pin),'Lid hinge pin')):
            T.transform(t,M)
            if 'on the lid' in nm: T.transform(t,R)
            add(t,nm,src.appearance)
    # Rests: printed, on the top rail; the lid leans past upright on them, so its own weight keeps it open
    u1,n1=fr(TH1); q=lambda s,h:(PX+u1[0]*s+n1[0]*h,PZ+u1[1]*s+n1[1]*h); poly=[(320,894),(339,894),(339,899),(329,899),q(48,9.5),q(68,9.5),(320,q(68,9.5)[1])]
    for y in(120.,590.):
        sk=o.component.sketches.add(o.component.xZConstructionPlane); pt=[sk.modelToSketchSpace(P(x/10,0,z/10)) for x,z in poly]
        for k in range(len(pt)): sk.sketchCurves.sketchLines.addByTwoPoints(pt[k],pt[(k+1)%len(pt)])
        e=o.component.features.extrudeFeatures; i=e.createInput(sk.profiles.item(0),adsk.fusion.FeatureOperations.NewBodyFeatureOperation); i.setSymmetricExtent(adsk.core.ValueInput.createByReal(2.),True); bd=e.add(i).bodies.item(0); t=T.copy(bd); bd.deleteMe(); sk.deleteMe()
        qb=t.boundingBox; mv=adsk.core.Matrix3D.create(); mv.translation=V(0,y/10-(qb.minPoint.y+qb.maxPoint.y)/2,0); T.transform(t,mv)
        T.booleanOperation(t,T.createCylinderOrCone(P(33.5,y/10,89),.275,P(33.5,y/10,90.5),.275),BT.DifferenceBooleanType); add(t,'Lid rest, PETG',black); add(slab(49,67,y-9,y+9,3,5,TH1),'Lid rest bumper, 2 mm stick-on',black)
        add(T.createCylinderOrCone(P(33.5,y/10,89.9),.425,P(33.5,y/10,90.4),.425),'Lid rest M5 cap screw head',src.appearance)
    for y,nm in ((80.0,'back'),(-9.8,'front')):
        end=T.createBox(adsk.core.OrientedBoundingBox3D.create(P(47.75,y,71.7),V(1,0,0),V(0,1,0),26.5,.4,35.4))
        T.booleanOperation(end,slab(-300,L+300,-200,900,0,600),adsk.fusion.BooleanTypes.DifferenceBooleanType); add(end,'Locker %s, 3 mm ACM triangle'%nm,white)
    print('lid 910 x %.0f, slope %.1f deg, swings %.0f deg, mass about %.1f kg (3.8 kg/m2), top edge open at Z %.0f'%(L-3,-TH0,TH1-TH0,.91*(L-3)/1000*3.8,PZ+L*fr(TH1)[0][1]))
