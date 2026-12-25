"""Cable chain E14 (MHTNC 25 x 77, R75) on X and Y, its printed supports, and the mini PC's two screws. DRAFT, 25 Dec 2026, not approved.

Run inside Fusion (fusion_mcp_execute). TARGET = None draws in a new empty document, in Type_0_v6.1's coordinates
(gantry at the back, spindle X -235). To put it into the live model set TARGET = 'Type_0_v6.1', then hide the 10 old
support bodies and move the home sensor and its target by hand (see NOTES). Clearances over full travel: tools/v6_chain_clearance.py.

Chain sizes are the seller's table (docs/v6-cable-schedule.md): 40 x 96 outside, 25 x 77 inside, R75. Link pitch and end
connectors are not known, so the links are not drawn and the 4.7 connector holes are left out: drill them from the real chain.
NOTES: the X chain bracket takes the roller holes at X -185 and the home sensor those at X -285; the sensor's target moves
from X 270 to 170; new M6 tube holes at X 285 (was 300) and X -190 (was -300), Z 372.5 and 387.5.
"""
import adsk.core,adsk.fusion,math
TARGET=None
P=adsk.core.Point3D.create; V=adsk.core.Vector3D.create
T=adsk.fusion.TemporaryBRepManager.get(); BT=adsk.fusion.BooleanTypes
R,H,W=75.0,40.0,96.0
def box(x0,x1,y0,y1,z0,z1):
    return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/20,(y0+y1)/20,(z0+z1)/20),V(1,0,0),V(0,1,0),(x1-x0)/10,(y1-y0)/10,(z1-z0)/10))
def cyl(p,q,d): return T.createCylinderOrCone(P(*[v/10 for v in p]),d/20,P(*[v/10 for v in q]),d/20)
def cut(b,*t):
    for x in t: T.booleanOperation(b,x,BT.DifferenceBooleanType)
    return b
def add(b,*t):
    for x in t: T.booleanOperation(b,x,BT.UnionBooleanType)
    return b
def swap(b):  # mirror a support drawn for the X axis (runs in X, reaches out in Y) into the Y axis one (runs in Y, reaches out in X)
    m=adsk.core.Matrix3D.create(); m.setWithArray([0,1,0,0, 1,0,0,0, 0,0,1,0, 0,0,0,1]); T.transform(b,m); return b
def chain(af,am,c,w0,zl,ax):
    zc=zl+H/2+R; w1=w0+W
    def solid(half,i):
        a,b=w0+i,w1-i
        cy=lambda r:cyl((c,a,zc),(c,b,zc),2*r)
        s=cut(cy(R+half),cy(R-half),box(c,c+400,a-5,b+5,zc-200,zc+200))
        return add(s,*[box(c,u,a,b,z-half,z+half) for u,z in((af,zc-R),(am,zc+R)) if u>c+.01])
    s=cut(solid(H/2,0),solid(12.5,9.5)); return swap(s) if ax=='Y' else s
def centre(af,am,L): return (af+am+math.pi*R-L)/2
def support(u0,u1,uh,face,out,ztop,zh,ax,up=True,half=15,th=10):
    """Printed L bracket: 5 thick lip on the steel with 2 holes 6.6 (M6 x 12, as before), shelf from the face out to `out`, top at ztop."""
    a,b=uh-half,uh+half; zl=(ztop-th,ztop+34.3) if up else (ztop-40,ztop)
    s=add(box(u0,u1,face,out,ztop-th,ztop),box(a,b,face,face+5,*zl))
    if not up: s=add(s,*[cut(box(x,x+6,face,face+80,ztop-40,ztop),cyl((x-1,face+80,ztop-80),(x+7,face+80,ztop-80),140)) for x in(a,b-6)])
    for z in zh: cut(s,cyl((uh,face-1,z),(uh,face+6,z),6.6))
    return swap(s) if ax=='Y' else s
def parts():
    out=[]; A=lambda n,b,c:out.append((n,b,c))
    # X axis: shelf reaches Y 792.5, chain at Y 696.5 to 792.5, lower run on Z 360, upper run on Z 510
    xf,xm,L=257.0,-205.0,703.6
    A('E14 X chain 25x77 R75 (as drawn: spindle far left)',chain(xf,xm,centre(xf,xm,L),696.5,360.0,'X'),'chain')
    A('X chain fixed end support (PETG)',support(257,302,285,676.5,792.5,360,(372.5,387.5),'X'),'print')
    for u in(0,-190): A('X chain support at X %d (PETG)'%u,support(u-9,u+9,u,676.5,792.5,360,(372.5,387.5),'X',half=9),'print')
    A('X chain moving end support (PETG)',support(-205,-160,-185,676.5,792.5,510,(477.5,492.5),'X',up=False,th=6),'print')
    # Y axis: chain at X 423 to 519, lower run on Z 130, upper run on Z 280
    yf,ym,L=626.5,526.5,800.6
    A('E14 Y chain 25x77 R75 (as drawn: gantry at the back)',chain(yf,ym,centre(yf,ym,L),423.0,130.0,'Y'),'chain')
    A('Y chain fixed end support (PETG)',support(626.5,671.5,641.5,405,519,130,(142.5,157.5),'Y'),'print')
    for u in(41.5,341.5): A('Y chain support at Y %g (PETG)'%u,support(u-9,u+9,u,405,519,130,(142.5,157.5),'Y',half=9),'print')
    A('Y chain moving end support (PETG)',support(526.5,571.5,541.5,405,519,280,(247.5,262.5),'Y',up=False,th=6),'print')
    # Mini PC: two M3 x 20 through the 12 mm ply into the case's own brass inserts (X 445, Z 365.5 and 450.5, 85 apart)
    ply=box(326,610,-80,-68,298,519)
    for z in(365.5,450.5): cut(ply,cyl((445,-81,z),(445,-67,z),3.4))
    for x in(335,600):
        for z in(312,408,505): cut(ply,cyl((x,-81,z),(x,-67,z),5.5))
    for z in(351.5,475.1): cut(ply,cyl((559,-81,z),(559,-67,z),6.5))
    A('Arm mounting plate, 12 mm ply 284x221, 2 more holes 3.4',ply,'ply')
    for i,z in enumerate((365.5,450.5)): A('M3x20 pan head + 9 mm washer, mini PC %d'%(i+1),add(cyl((445,-80.8,z),(445,-60.8,z),3),cyl((445,-83.2,z),(445,-80.8,z),5.6),cut(cyl((445,-80.8,z),(445,-80,z),9),cyl((445,-81,z),(445,-79,z),3))),'steel')
    return out
def run(_c):
    app=adsk.core.Application.get(); before=app.activeDocument; NAME='Cable chains and mini PC mount (DRAFT)'
    doc=None
    for d in app.documents:
        g=adsk.fusion.Design.cast(d.products.itemByProductType('DesignProductType'))
        if g and (d.name==TARGET if TARGET else any(o.component.name==NAME for o in g.rootComponent.occurrences) and not d.name.startswith('Type_0_v6.1')): doc=d
    if doc: doc.activate()
    else: doc=app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    try:
        g=adsk.fusion.Design.cast(app.activeProduct)
        if not TARGET: g.designType=adsk.fusion.DesignTypes.DirectDesignType
        root=g.rootComponent; old=[o for o in root.occurrences if o.component.name==NAME]
        for o in old: o.deleteMe()   # only this script's own component
        comp=root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component; comp.name=NAME
        for n,b,k in parts():
            x=comp.bRepBodies.add(b); x.name=n; q=x.boundingBox
            print(n,'| solid',x.isSolid,'lumps',x.lumps.count,'cm3 %.1f'%x.volume,[round(v*10,1) for v in(q.minPoint.x,q.maxPoint.x,q.minPoint.y,q.maxPoint.y,q.minPoint.z,q.maxPoint.z)])
        print('in',doc.name,'saved',doc.isSaved)
    finally: before.activate(); print('active again:',app.activeDocument.name)
