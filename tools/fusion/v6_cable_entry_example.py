"""EXAMPLE for the owner (25 Dec 2026, not approved): cable entry box for the 8 motor sockets (D-492) and the second e-stop (E26, D-91) on the left front leg.
Run inside Fusion with Type_0_v6.1 active. Only reads it: the example goes into a new, unsaved document with copies of the bodies round it.
GX16 sizes are from Olimex's dimension drawing; the DB15 plug and socket sizes are ROUGH (no model or drawing yet)."""
import adsk.core, adsk.fusion, os
REPO='D:/Repos/Type_0_CNC/'; CX=493.; PITCH=38.; Y0,Y1=52.,125.; ZT=74.; ZR=142.; W=4.; ZDB,ZGX=98.,126.; HOLES=((464.,88.),(522.,88.))
def run(_c):
    app=adsk.core.Application.get(); src=next(d for d in app.documents if d.name.startswith('Type_0_v6.1'))
    if app.activeDocument!=src: src.activate()
    sd=adsk.fusion.Design.cast(app.activeProduct); was=src.isModified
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
            if n.startswith(('Bench','Keyboard','Console','Enclosure','Doors','Electronics')) or (n.startswith('Machine') and q[1]>250 and q[4]<300 and q[2]<450): keep.append((n.split(' (')[0],b.name,T.copy(b),b.appearance))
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
            for x,y in HOLES: cut(t,cyl((x,y,30),(x,y,80),50))
        b=comp(n).bRepBodies.add(t); b.name=bn
        if a: b.appearance=ap(a)
    lib=app.materialLibraries.itemByName('Fusion Appearance Library')
    def paint(nm,rgb):
        a=lib.appearances.itemByName('Plastic - Matte (Yellow)') or lib.appearances.item(0); c=des.appearances.addByCopy(a,nm)
        for p in c.appearanceProperties:
            if p.objectType==adsk.core.ColorProperty.classType(): p.value=adsk.core.Color.create(*rgb,255); break
        return c
    ye,og,me,gr,rd=paint('ex yellow',(245,200,0)),paint('ex orange',(235,110,20)),paint('ex metal',(170,175,180)),paint('ex dark',(45,45,50)),paint('ex red',(200,20,20))
    ex=comp('EXAMPLE cable entry'); es=comp('EXAMPLE second e-stop'); new=[]
    def put(c,t,nm,a): b=c.bRepBodies.add(t); b.name=nm; b.appearance=a; new.append(b); return b
    xs=[CX+PITCH*(i-1.5) for i in range(4)]; X0,X1=CX-82,CX+82
    t=box(X0,X1,Y0,Y1,ZT,ZR); cut(t,box(X0+W,X1-W,Y0+W,Y1-W,ZT-1,ZR-W)); add(t,box(X0,X1,Y1-1,Y1+18,ZR-W,ZR))
    for y0,y1 in((Y0-16,Y0+1),(Y1-1,Y1+16)): add(t,box(X0,X1,y0,y1,ZT,ZT+5))
    for x in(X0+12,X1-12):
        for y in(Y0-8,Y1+8): cut(t,cyl((x,y,ZT-1),(x,y,ZT+6),5))
    for x in xs:
        cut(t,cyl((x,Y1-W-1,ZGX),(x,Y1+1,ZGX),16.3)); cut(t,box(x-10,x+10,Y1-W-1,Y1+1,ZDB-5.5,ZDB+5.5))
        for s in(-12.5,12.5): cut(t,cyl((x+s,Y1-W-1,ZDB),(x+s,Y1+1,ZDB),3.2))
    put(ex,t,'Cable entry box, PETG print',og)
    for x,ax in zip(xs,('X','Y1','Y2','Z')):
        g=cyl((x,Y1,ZGX),(x,Y1+1.8,ZGX),18.8); add(g,cyl((x,Y1-11.3,ZGX),(x,Y1,ZGX),16)); put(ex,g,ax+' motor socket GX16-4',me)
        g=cyl((x,Y1+1.8,ZGX),(x,Y1+8.7,ZGX),18.8); add(g,cyl((x,Y1+8.7,ZGX),(x,Y1+32.6,ZGX),14.7)); put(ex,g,ax+' motor plug GX16-4',gr)
        g=box(x-15.4,x+15.4,Y1,Y1+1,ZDB-6.3,ZDB+6.3); add(g,box(x-9.5,x+9.5,Y1-9,Y1,ZDB-5,ZDB+5)); put(ex,g,ax+' encoder socket DB15, ROUGH',me)
        put(ex,box(x-16.5,x+16.5,Y1+1,Y1+46,ZDB-8,ZDB+8),ax+' encoder plug DB15, ROUGH',gr)
    # second e-stop: the real E26 print files on the left front leg, box back on the leg's front face (Y -100), gland hole down
    im=app.importManager; M=adsk.core.Matrix3D.create(); LX,LZ=-387.,-7.
    M.setWithCoordinateSystem(P(LX,-100,LZ),V(1,0,0),V(0,0,1),V(0,-1,0))
    for f,dz in(('body',0),('lid',78)):
        tmp=comp('import '+f); im.importToTarget(im.createSTEPImportOptions(REPO+'cad/v2/out/print/E26_estop_box_%s.step'%f),tmp)
        src_b=list(tmp.bRepBodies)+[b for o in tmp.allOccurrences for b in o.component.bRepBodies]; assert len(src_b)==1,len(src_b)
        t=T.copy(src_b[0]); m=adsk.core.Matrix3D.create(); m.translation=V(0,0,dz/10); T.transform(t,m); T.transform(t,M); put(es,t,'E26 e-stop box '+f,ye)
        next(o for o in root.occurrences if o.component==tmp).deleteMe()
    f=-100-82.; g=cyl((LX,f,LZ),(LX,f-19,LZ),28); add(g,cyl((LX,f-19,LZ),(LX,f-33,LZ),40)); put(es,g,'E08 mushroom 40, ROUGH (same sizes as the panel one)',rd)
    # overlap check of every new body against the copies
    near=[b for n,c in comps.items() if not n.startswith(('EXAMPLE','import')) for b in c.bRepBodies]; bad=0
    for a in new:
        qa=mm(a)
        for b in near:
            qb=mm(b)
            if all(qa[i]<qb[i+1]-.05 and qb[i]<qa[i+1]-.05 for i in(0,2,4)):
                t=T.copy(a); T.booleanOperation(t,T.copy(b),BT.IntersectionBooleanType)
                if t.volume*1000>.5: bad+=1; print('CLASH',a.name,b.name,round(t.volume*1000,1),'mm3')
    print('clashes',bad,'of',len(new),'new bodies against',len(near)); print('box',[round(v,1) for v in mm(new[0])],'solid',new[0].isSolid,'lumps',new[0].lumps.count)
    print('Type_0_v6.1 modified before/after',was,src.isModified,'| new doc',doc.name)
