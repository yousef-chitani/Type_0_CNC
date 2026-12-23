"""Concept sketch: tool locker with a sloped lid over the low right bay (23 Dec 2026, not approved). Run inside Fusion AFTER
v6_small_enclosure_console.py, with that unsaved sketch document active. Re-runnable; hide or delete its component to undo."""
import adsk.core, adsk.fusion, math
OPEN=0   # lid angle in degrees, 0 = closed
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
    a,b=(346.,892.),(609.,541.)                       # underside line of the lid, (x,z): top right rail to outer bay rail
    L=math.hypot(b[0]-a[0],b[1]-a[1]); u=((b[0]-a[0])/L,(b[1]-a[1])/L); n=(-u[1],u[0])
    def slab(s0,s1,y0,y1,h0,h1):
        s,h=(s0+s1)/2,(h0+h1)/2
        return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((a[0]+u[0]*s+n[0]*h)/10,(y0+y1)/20,(a[1]+u[1]*s+n[1]*h)/10),V(u[0],0,u[1]),V(0,1,0),(s1-s0)/10,(y1-y0)/10,(h1-h0)/10))
    lid=[(slab(0,L,-80,810,0,3),'Locker lid, 3 mm ACM, 890x%.0f'%L,white),(slab(L-70,L-55,285,425,3,28),'Locker lid pull',black)]
    M=adsk.core.Matrix3D.create(); M.setToRotation(math.radians(-OPEN),V(0,1,0),P(a[0]/10,0,a[1]/10))
    for t,nm,ap in lid:
        if OPEN: T.transform(t,M)
        add(t,nm,ap)
    for y,nm in ((80.0,'back'),(-7.8,'front')):          # the front one sits behind the monitor post
        end=T.createBox(adsk.core.OrientedBoundingBox3D.create(P(47.75,y,71.7),V(1,0,0),V(0,1,0),26.5,.4,35.4))
        T.booleanOperation(end,slab(-300,L+300,-200,900,0,600),adsk.fusion.BooleanTypes.DifferenceBooleanType); add(end,'Locker %s, 3 mm ACM triangle'%nm,white)
    print('lid 890 x %.0f, slope %.0f deg from level, area %.2f m2 with both ends'%(L,math.degrees(math.atan2(-u[1],u[0])),(890*L+265*354)/1e6))
