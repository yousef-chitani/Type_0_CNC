"""Concept sketch of a smaller enclosure (23 Dec 2026, not approved). Run inside Fusion with Type_0_v6 active:
copies the real bodies into a new unsaved document; Type_0_v6 is not changed."""
import adsk.core, adsk.fusion, math
def run(_c):
    app=adsk.core.Application.get()
    src=app.activeDocument
    assert src.name.startswith('Type_0_v6'), src.name
    root=adsk.fusion.Design.cast(app.activeProduct).rootComponent
    T=adsk.fusion.TemporaryBRepManager.get(); P=adsk.core.Point3D.create; V=adsk.core.Vector3D.create
    out={}; miss=[]
    def bx(x0,x1,y0,y1,z0,z1):
        o=adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/20,(y0+y1)/20,(z0+z1)/20),V(1,0,0),V(0,1,0),(x1-x0)/10,(y1-y0)/10,(z1-z0)/10)
        return T.createBox(o)
    def mv(dx=0,dy=0,dz=0):
        m=adsk.core.Matrix3D.create(); m.translation=V(dx/10,dy/10,dz/10); return m
    def put(g,b,name,ap): out.setdefault(g,[]).append((b,name,ap))
    def cp(g,b,m=None,clip=None,name=None):
        t=T.copy(b)
        if m: T.transform(t,m)
        if clip: T.booleanOperation(t,bx(*clip),adsk.fusion.BooleanTypes.IntersectionBooleanType)
        put(g,t,name or b.name,b.appearance)
    def allb(o):
        r=[b for b in o.bRepBodies if b.isLightBulbOn]
        for k in o.childOccurrences:
            if k.isLightBulbOn: r+=allb(k)
        return r
    def top(p): return next(o for o in root.occurrences if o.name.startswith(p))
    def kid(o,p): return next(k for k in o.childOccurrences if k.name.startswith(p))
    def body(o,p):
        for b in o.bRepBodies:
            if b.name.startswith(p): return b
        miss.append(p)
    # machine, unchanged
    for p in ('PrintNC Structure','Hardware','Printed-Milled','Zaxis','V6 Cast Base','V6 Y Motor','V6 X Motor','V6 KSS','V6 Mod Y','V6 Mod X-Roller'):
        for b in allb(top(p)): cp('Machine (unchanged)',b)
    E=top('V6 Enclosure'); W=kid(E,'V6 Enclosure Panels'); H=kid(E,'V6 HMI'); F=kid(E,'V6 Enclosure Finish'); X=kid(E,'V6 Real'); 
    G='Enclosure (smaller)'
    for b in allb(W): cp(G,b)
    for p in ('Door - Front Left','Door - Front Right'):
        for b in allb(kid(E,p)): cp(G,b)
    for b in F.bRepBodies:
        if b.isLightBulbOn and 'Left' in b.name and 'HMI' not in b.name: cp(G,b)
    def ex(n,m=None,clip=None,nm=None):
        for b in allb(kid(X,n)): cp(G,b,m,clip,nm or n)
    for i in (2,3,4,5,8,9): ex('2020 Vendor L820:%d'%i)
    for i in (2,3,4,5): ex('2020 Vendor L650:%d'%i)
    for i in (2,3): ex('2020 Vendor L60:%d'%i)
    for i in (2,4,6,9): ex('2020 Vendor L870:%d'%i)
    for i in (1,2): ex('2040 Vendor L870:%d'%i)
    for i in range(2,8): ex('Hinge 2020 38x30 (Vendor Drawing):%d'%i)
    D=-185
    for i in (6,7): ex('2020 Vendor L820:%d'%i,mv(D),(580,620,-110,820,74,540),'2020 bay post L466')
    ex('2020 Vendor L870:8',mv(D)); ex('2020 Vendor L870:7',mv(D,0,-354))
    c=(345,590,-110,820,0,900)
    for i,dz in ((2,0),(3,0),(4,-354),(5,0),(6,-354)): ex('2020 Vendor L430:%d'%i,mv(0,0,dz),c,'2020 bay rail L245')
    ex('2020 Vendor L604:2',mv(-67),(500,560,-110,0,540,874),'2020 monitor spine L334')
    ex('2020 Vendor L430:4',None,(345,541,-110,0,870,900),'2020 monitor top bar L196')
    acp=body(W,'ACP Opaque Roof').appearance
    put(G,bx(345,590,-80,790,528,532),'ACP bay roof 245x870',acp)
    put(G,bx(345,590,798,802,94,520),'ACP bay rear 245x426',acp)
    put(G,bx(345,590,-100,-96,270,520),'ACP bay front 245x250',acp)
    put('Doors (hide to see inside)',bx(610,614,-78,788,96,518),'ACP bay side door 866x422',acp)
    M='Monitor and controls'
    for b in H.bRepBodies:
        if b.isLightBulbOn and any(s in b.name for s in ('VESA 100','Monitor','Bezel','Display')): cp(M,b,mv(-67))
    for b in allb(kid(H,'Switch Plate')): cp(M,b,mv(-140))
    for b in allb(kid(H,'RS PRO')): cp(M,b,mv(-93))
    put(M,bx(345,590,-104,-100,94,250),'Control face 245x156',acp)
    pc=body(H,'E02 Mini-PC'); m=adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(P(-80,68,-51.1),V(1,0,0),V(0,0,1),V(0,-1,0)); EL='Electronics (820x330, under the bench front)'
    cp(EL,pc,m)
    m=adsk.core.Matrix3D.create(); m.setWithCoordinateSystem(P(-26.75,49.3,-93.2),V(0,-1,0),V(1,0,0),V(0,0,1))
    for b in allb(top('V6 Open Backplate')): cp(EL,b,m)
    for b in allb(top('V6 Pneumatic')): cp('Pneumatics (320x320, under the bench back)',b,mv(-240,22,-580))
    B=top('V6 Bench'); K='Bench (1035 wide)'
    put(K,bx(-425,610,-170,830,38,56),'Top layer 1, 1035x1000',body(B,'Bench Top Layer 1').appearance)
    put(K,bx(-425,610,-170,830,56,74),'Top layer 2, 1035x1000',body(B,'Bench Top Layer 2').appearance)
    t=bx(420,520,0,130,30,80)
    drain=T.createCylinderOrCone(P(0,66,3),3.25,P(0,66,8),3.25)  # existing 65 mm drain hole
    for q in out[K][-2:]:
        for c0 in (t,drain): T.booleanOperation(q[0],c0,adsk.fusion.BooleanTypes.DifferenceBooleanType)
    cl=(-339,524,-200,900,-700,60)
    for b in B.bRepBodies:
        n=b.name
        if n.startswith('Bench Top') or 'Batten' in n or 'Mini-PC' in n: continue
        if n.startswith(('Lower Shelf','Watertight','Front Apron','Front Rail','Rear Apron','Rear Rail')): cp(K,b,None,cl)
        elif n.startswith('Bench Back'): cp(K,b,None,(-425,600,800,840,-700,60))
        elif n.startswith(('Bench Side Panel R','Leg R','Side Apron R','Side Rail R','T02 Foot R')): cp(K,b,mv(D))
        elif n.startswith('S05'): cp('Coolant and sump',b,mv(-200,-100))
        elif n.startswith(('Euro','Sump','Stage 3')): cp('Coolant and sump',b,mv(-230))
        elif n.startswith(('Stage 1','Straight')): cp('Coolant and sump',b)
        else: cp(K,b)
    for b in allb(kid(B,'Door - Bench')): cp('Doors (hide to see inside)',b,mv(D))
    ply=body(B,'Lower Shelf').appearance
    put('Doors (hide to see inside)',bx(-337,91,-150,-138,-589,-53),'Electronics door L',ply)
    put('Doors (hide to see inside)',bx(94,522,-150,-138,-589,-53),'Electronics door R',ply)
    # new doc
    doc=app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    d=adsk.fusion.Design.cast(app.activeProduct); d.designType=adsk.fusion.DesignTypes.DirectDesignType
    cache={}
    for g,l in out.items():
        o=d.rootComponent.occurrences.addNewComponent(adsk.core.Matrix3D.create()); o.component.name=g; bad=0
        for b,n,a in l:
            if b.volume<=0: bad+=1; continue
            nb=o.component.bRepBodies.add(b); nb.name=n
            if a:
                if a.name not in cache:
                    try: cache[a.name]=d.appearances.itemByName(a.name) or d.appearances.addByCopy(a,a.name)
                    except Exception: cache[a.name]=None
                if cache[a.name]: nb.appearance=cache[a.name]
        q=o.boundingBox; print(g,len(l),'bad',bad,[round(v*10) for v in (q.minPoint.x,q.maxPoint.x,q.minPoint.y,q.maxPoint.y,q.minPoint.z,q.maxPoint.z)])
    app.activeViewport.fit(); print('missing',miss,'| v6 modified:',src.isModified,'| new doc:',doc.name)
