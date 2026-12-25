"""EXAMPLE for the owner (25 Dec 2026, position approved, D-500): cable entry box for the 8 motor sockets (D-492), beside the Y cable chain.
Only reads Type_0_v6.1 (never activates it): the example goes into a new, unsaved document with copies of the bodies round it.
The chain is the draft in v6_cable_chain.py (X 423 to 519), at the front of the travel; its whole sweep, with its supports, is part of the check.
GX16 sizes are from Olimex's dimension drawing; the DB15 plug is ROUGH. The DB15 socket block agrees with the real model, cad/vendor/norcomp_180_m15_203l001.step (use it in the real model).
Openings widened to 20.2 x 11.6 after measuring it (body 19.3 x 10.96); not re-run since."""
import adsk.core, adsk.fusion, os
REPO='D:/Repos/Type_0_CNC/'; X0,X1=524.,586.; XD,XG=542.,570.5; Y0,Y1=20.,118.; ZT=74.; ZR=198.; W=4.; ROWS=(96.,124.,152.,180.); HOLES=((547.,44.),(547.,94.)); HD=42; SWEEP=(405.,519.,-35.,672.,117.,327.)
def run(_c):
    app=adsk.core.Application.get(); src=next(d for d in app.documents if d.name.startswith('Type_0_v6.1'))
    first=app.activeDocument; sd=adsk.fusion.Design.cast(src.products.itemByProductType('DesignProductType')); was=src.isModified
    T=adsk.fusion.TemporaryBRepManager.get(); BT=adsk.fusion.BooleanTypes; V=adsk.core.Vector3D.create
    P=lambda x,y,z:adsk.core.Point3D.create(x/10,y/10,z/10)
    box=lambda x0,x1,y0,y1,z0,z1:T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),V(1,0,0),V(0,1,0),(x1-x0)/10,(y1-y0)/10,(z1-z0)/10))
    cyl=lambda a,b,d:T.createCylinderOrCone(P(*a),d/20,P(*b),d/20)
    cut=lambda t,u:T.booleanOperation(t,u,BT.DifferenceBooleanType); add=lambda t,u:T.booleanOperation(t,u,BT.UnionBooleanType)
    mm=lambda b:[v*10 for v in(b.boundingBox.minPoint.x,b.boundingBox.maxPoint.x,b.boundingBox.minPoint.y,b.boundingBox.maxPoint.y,b.boundingBox.minPoint.z,b.boundingBox.maxPoint.z)]
    keep=[]
    for o in sd.rootComponent.occurrences:
        n=o.name
        for b in o.component.bRepBodies:
            if not b.isLightBulbOn: continue
            q=mm(b)
            if n.startswith(('Bench','Keyboard','Console','Enclosure','Doors','Electronics')) or (n.startswith('Machine') and q[1]>250 and q[4]<330 and q[2]<700): keep.append((n.split(' (')[0],b.name,T.copy(b),b.appearance))
    doc=app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType); des=adsk.fusion.Design.cast(app.activeProduct); des.designType=adsk.fusion.DesignTypes.DirectDesignType; root=des.rootComponent
    comps={}; aps={}
    def comp(n):
        if n not in comps: o=root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); o.component.name=n; comps[n]=o.component
        return comps[n]
    def ap(a):
        if a.name not in aps: aps[a.name]=des.appearances.itemByName(a.name) or des.appearances.addByCopy(a,a.name)
        return aps[a.name]
    by=lambda *w:next((a for _,n,_,a in keep if any(x in n for x in w)),None)
    for n,bn,t,a in keep:
        if bn.startswith('Top layer'):
            for x,y in HOLES: cut(t,cyl((x,y,30),(x,y,80),HD))
        b=comp(n).bRepBodies.add(t); b.name=bn
        if a: b.appearance=ap(a)
    lib=app.materialLibraries.itemByName('Fusion Appearance Library')
    def paint(nm,rgb):
        a=lib.appearances.itemByName('Plastic - Matte (Yellow)') or lib.appearances.item(0); c=des.appearances.addByCopy(a,nm)
        for p in c.appearanceProperties:
            if p.objectType==adsk.core.ColorProperty.classType(): p.value=adsk.core.Color.create(*rgb,255); break
        return c
    og,me,gr,bl=paint('ex orange',(235,110,20)),paint('ex metal',(170,175,180)),paint('ex dark',(45,45,50)),paint('ex blue',(40,110,200))
    ex=comp('EXAMPLE cable entry'); ch=comp('EXAMPLE Y chain, front of travel'); new=[]
    def put(c,t,nm,a): b=c.bRepBodies.add(t); b.name=nm; b.appearance=a; new.append(b); return b
    t=box(X0,X1,Y0,Y1,ZT,ZR); cut(t,box(X0+W,X1-W,Y0+W,Y1-W,ZT-1,ZR-W)); add(t,box(X0,X1,Y1-1,Y1+18,ZR-W,ZR))
    for y0,y1 in((Y0-16,Y0+1),(Y1-1,Y1+16)): add(t,box(X0,X1,y0,y1,ZT,ZT+5))
    for x in(X0+10,X1-10):
        for y in(Y0-8,Y1+8): cut(t,cyl((x,y,ZT-1),(x,y,ZT+6),5))
    for z in ROWS:
        cut(t,cyl((XG,Y1-W-1,z),(XG,Y1+1,z),16.3)); cut(t,box(XD-10.1,XD+10.1,Y1-W-1,Y1+1,z-5.8,z+5.8))
        for s in(-12.5,12.5): cut(t,cyl((XD+s,Y1-W-1,z),(XD+s,Y1+1,z),3.2))
    put(ex,t,'Cable entry box, PETG print',og)
    for z,ax in zip(ROWS,('X','Y1','Y2','Z')):
        g=cyl((XG,Y1,z),(XG,Y1+1.8,z),18.8); add(g,cyl((XG,Y1-11.3,z),(XG,Y1,z),16)); put(ex,g,ax+' motor socket GX16-4',me)
        g=cyl((XG,Y1+1.8,z),(XG,Y1+8.7,z),18.8); add(g,cyl((XG,Y1+8.7,z),(XG,Y1+32.6,z),14.7)); put(ex,g,ax+' motor plug GX16-4',gr)
        g=box(XD-15.4,XD+15.4,Y1,Y1+1,z-6.3,z+6.3); add(g,box(XD-9.5,XD+9.5,Y1-9,Y1,z-5,z+5)); put(ex,g,ax+' encoder socket DB15, ROUGH',me)
        put(ex,box(XD-16.5,XD+16.5,Y1+1,Y1+46,z-8,z+8),ax+' encoder plug DB15, ROUGH',gr)
    # the chain with the gantry at the front: loop centre Y 64, lower run on Z 130, fixed end Y 626.5
    CY,LO=64.,130.; xa,xb=423.,519.; zc=LO+95
    t=cyl((xa,CY,zc),(xb,CY,zc),190); cut(t,cyl((xa-1,CY,zc),(xb+1,CY,zc),110)); cut(t,box(xa-1,xb+1,CY,CY+200,zc-100,zc+100))
    add(t,box(xa,xb,CY-.01,626.5,LO,LO+40)); add(t,box(xa,xb,CY-.01,CY+3,LO+150,LO+190)); cb=ch.bRepBodies.add(t); cb.name='Y chain 25 x 77 R75 (seller sizes), gantry at the front'; cb.appearance=bl
    near=[(b.name,b) for n,c in comps.items() if not n.startswith('EXAMPLE') for b in c.bRepBodies]+[('CHAIN SWEEP, whole travel',box(*SWEEP))]; bad=0
    for a in new:
        qa=mm(a)
        for nb,b in near+[(o.name,o) for o in new if o.name>a.name]:
            qb=mm(b)
            if all(qa[i]<qb[i+1]-.05 and qb[i]<qa[i+1]-.05 for i in(0,2,4)):
                t=T.copy(a); T.booleanOperation(t,T.copy(b),BT.IntersectionBooleanType)
                if t.volume*1000>.5: bad+=1; print('CLASH',a.name,'/',nb,round(t.volume*1000,1),'mm3')
    print('clashes',bad,'of',len(new),'new bodies against',len(near)); print('box',[round(v,1) for v in mm(new[0])],'solid',new[0].isSolid,'lumps',new[0].lumps.count)
    vp=app.activeViewport; c=vp.camera; c.isSmoothTransition=False; c.cameraType=adsk.core.CameraTypes.OrthographicCameraType
    for o in root.occurrences:
        if any(h in o.component.name for h in('Doors','Enclosure','Electronics')): o.isLightBulbOn=False
    c.eye=P(1300,1250,850); c.target=P(500,190,150); c.upVector=V(0,0,1); c.viewExtents=52; vp.camera=c; adsk.doEvents(); vp.refresh()
    print('picture',vp.saveAsImageFile(REPO+'docs/sketches/v6-example-cable-entry.png',1400,1000))
    print('Type_0_v6.1 modified before/after',was,src.isModified)
    if first.isValid: first.activate()
    print('active again',app.activeDocument.name)
