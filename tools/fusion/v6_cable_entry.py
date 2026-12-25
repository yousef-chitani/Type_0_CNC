"""Motor cable entry box (D-500) into the live Type_0_v6.1: box, screw-on lid, 4 GX16-4 and 4 real 15-pin DB sockets.
The cables drop through the 65 mm cable hole already in the bench top at (530, 80) (D-480): no new holes. Added 25 Dec 2026, saved as version 9.
Run inside Fusion with Type_0_v6.1 open. WRITE = False only checks. Refuses to run twice. Does not save.
Changes from the approved example: lid held by 4 M3 (the socket nuts must be reachable), box 10 higher for the lid's posts, rear flange 18 longer
(screws clear of the lip and sockets), no bench holes of its own.
GX16: from Olimex's dimension drawing. DB15: NorComp's own model. The plugs (DB15 plug ROUGH) and the Y chain's sweep are only checked, not added."""
import adsk.core, adsk.fusion
WRITE=False; REPO='D:/Repos/Type_0_CNC/'; NAME='Motor cable entry (D-500)'
X0,X1=524.,586.; XD,XG=542.,570.5; Y0,Y1=20.,118.; ZT=74.; ZL=204.; ZR=208.; W=4.; ROWS=(96.,124.,152.,180.);
SCREWS=((534.,12.),(576.,12.),(534.,146.),(576.,146.)); POSTS=((X0+W+4,Y0+W+4),(X1-W-4,Y0+W+4),(X0+W+4,Y1-W-4),(X1-W-4,Y1-W-4)); SWEEP=(405.,519.,-35.,672.,117.,327.)
def run(_c):
    app=adsk.core.Application.get(); doc=next(d for d in app.documents if d.name=='Type_0_v6.1' or d.name.startswith('Type_0_v6.1 v'))
    if app.activeDocument!=doc: doc.activate()
    des=adsk.fusion.Design.cast(app.activeProduct); root=des.rootComponent; print(doc.name,'version',doc.dataFile.versionNumber,'modified',doc.isModified)
    assert not any(o.component.name==NAME for o in root.occurrences),'already there'
    T=adsk.fusion.TemporaryBRepManager.get(); BT=adsk.fusion.BooleanTypes; V=adsk.core.Vector3D.create
    P=lambda x,y,z:adsk.core.Point3D.create(x/10,y/10,z/10)
    box=lambda x0,x1,y0,y1,z0,z1:T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),V(1,0,0),V(0,1,0),(x1-x0)/10,(y1-y0)/10,(z1-z0)/10))
    cyl=lambda a,b,d:T.createCylinderOrCone(P(*a),d/20,P(*b),d/20)
    cut=lambda t,u:T.booleanOperation(t,u,BT.DifferenceBooleanType); add=lambda t,u:T.booleanOperation(t,u,BT.UnionBooleanType)
    mm=lambda b:[v*10 for v in(b.boundingBox.minPoint.x,b.boundingBox.maxPoint.x,b.boundingBox.minPoint.y,b.boundingBox.maxPoint.y,b.boundingBox.minPoint.z,b.boundingBox.maxPoint.z)]
    t=box(X0,X1,Y0,Y1,ZT,ZL); cut(t,box(X0+W,X1-W,Y0+W,Y1-W,ZT-1,ZL+1))
    add(t,box(X0,X1,4,Y0+1,ZT,ZT+5)); add(t,box(X0,X1,Y1-1,154,ZT,ZT+5))
    for x,y in SCREWS: cut(t,cyl((x,y,ZT-1),(x,y,ZT+6),5))
    for x,y in POSTS: add(t,box(x-4.5,x+4.5,y-4.5,y+4.5,ZL-10,ZL)); cut(t,cyl((x,y,ZL-9),(x,y,ZL+1),2.8))
    for z in ROWS:
        cut(t,cyl((XG,Y1-W-1,z),(XG,Y1+1,z),16.3)); cut(t,box(XD-10.1,XD+10.1,Y1-W-1,Y1+1,z-5.8,z+5.8))
        for s in(-12.5,12.5): cut(t,cyl((XD+s,Y1-W-1,z),(XD+s,Y1+1,z),3.2))
    lid=box(X0,X1,Y0,Y1+18,ZL,ZR)
    for x,y in POSTS: cut(lid,cyl((x,y,ZL-1),(x,y,ZR+1),3.4))
    new=[('Cable entry box (PETG)',t,'p'),('Cable entry lid with drip lip (PETG)',lid,'p')]; chk=[]
    n0=root.occurrences.count
    app.importManager.importToTarget(app.importManager.createSTEPImportOptions(REPO+'cad/vendor/norcomp_180_m15_203l001.step'),root)
    tmp=[root.occurrences.item(i) for i in range(n0,root.occurrences.count)]; src=[b for o in tmp for b in list(o.component.bRepBodies)+[q for s in o.component.allOccurrences for q in s.component.bRepBodies]]
    assert len(tmp)==1 and len(src)==1,(len(tmp),len(src)); q=mm(src[0]); print('socket model',[round(v,2) for v in q]); db=T.copy(src[0]); tmp[0].deleteMe()
    for z,ax in zip(ROWS,('X','Y1','Y2','Z')):
        g=cyl((XG,Y1,z),(XG,Y1+1.8,z),18.8); add(g,cyl((XG,Y1-11.3,z),(XG,Y1,z),16)); new.append((ax+' motor socket GX16-4 (from drawing)',g,'m'))
        d=T.copy(db); m=adsk.core.Matrix3D.create(); m.setWithCoordinateSystem(P(XD+15.405,Y1+.8,z-6.3),V(-1,0,0),V(0,0,1),V(0,1,0)); T.transform(d,m); new.append((ax+' encoder socket DB15 (NorComp 180-M15)',d,'m'))
        g=cyl((XG,Y1+1.8,z),(XG,Y1+8.7,z),18.8); add(g,cyl((XG,Y1+8.7,z),(XG,Y1+32.6,z),14.7)); chk.append((ax+' motor plug',g)); chk.append((ax+' encoder plug ROUGH',box(XD-16.5,XD+16.5,Y1+6.8,Y1+46,z-8,z+8)))
        chk.append((ax+' GX16 nut, 22 across',cyl((XG,Y1-W-3,z),(XG,Y1-W,z),22)))
    for i,(x,y) in enumerate(SCREWS): chk.append(('driver line %d'%i,cyl((x,y,ZT+5.1),(x,y,ZR+60),9)))
    near=[(o.component.name[:18]+'/'+b.name,b,mm(b)) for o in root.occurrences for b in o.component.bRepBodies if not b.name.startswith('Top layer')]; sw=box(*SWEEP); near.append(('CHAIN SWEEP',sw,mm(sw)))
    bad=0; cand=0; items=[(n,b) for n,b,_ in new]+chk
    for i,(n,a) in enumerate(items):
        qa=mm(a)
        for m,b,qb in near+[(n2,b2,mm(b2)) for n2,b2 in items[i+1:]]:
            if 'GX16 nut' in n+m and 'motor socket' in n+m and n[:2]==m[:2]: continue   # each nut on its own thread
            if n.startswith('driver') and 'plug' in m or m.startswith('driver') and 'plug' in n: continue   # plugs are out when the box is screwed down
            if all(qa[k]<qb[k+1]-.05 and qb[k]<qa[k+1]-.05 for k in(0,2,4)):
                cand+=1; u=T.copy(a); T.booleanOperation(u,T.copy(b),BT.IntersectionBooleanType)
                if u.volume*1000>.5: bad+=1; print('CLASH',n,'/',m,round(u.volume*1000,1),'mm3')
    print('clashes',bad,'| bodies',len(items),'against',len(near),'| solid tests',cand)
    print('box',[round(v,1) for v in mm(t)],'solid',t.isSolid,'lumps',t.lumps.count,'| lid',[round(v,1) for v in mm(lid)],lid.lumps.count)
    if not WRITE or bad: print('nothing written, modified',doc.isModified); return
    occ=root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); occ.component.name=NAME
    def ap(*w): return next((b.appearance for o in root.occurrences for b in o.component.bRepBodies if any(x in b.name for x in w) and b.appearance),None)
    pr,me=ap('PETG'),ap('Y2 Motor Belt Plate')
    for n,b,k in new:
        r=occ.component.bRepBodies.add(b); r.name=n; a=pr if k=='p' else me
        if a: r.appearance=a
    print('added',occ.component.bRepBodies.count,'bodies; root parts',root.occurrences.count)
