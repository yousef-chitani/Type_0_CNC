"""Y front BK12 blocks 5.65 further back so the 725 screws seat (D-486, 24 Dec 2026). Already run: the result is in `Type_0_v6.1` (then called `Type_0 new layout 2026-12-24`).
Each riser is stretched behind its middle screw (41.5 -> 47.15 long); only the four BK12 taps, the step and the two rear screws move. Refuses to run twice."""
import adsk.core, adsk.fusion
S=5.65; CUT=26.
def run(_c):
    app=adsk.core.Application.get(); doc=app.activeDocument; assert doc.name.startswith('Type_0 new layout'),doc.name
    c=next(o for o in adsk.fusion.Design.cast(app.activeProduct).rootComponent.occurrences if o.name.startswith('Machine')).component
    T=adsk.fusion.TemporaryBRepManager.get(); P=lambda x,y,z:adsk.core.Point3D.create(x/10,y/10,z/10); V=adsk.core.Vector3D.create; B=adsk.fusion.BooleanTypes
    def box(x0,x1,y0,y1,z0,z1): return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),V(1,0,0),V(0,1,0),(x1-x0)/10,(y1-y0)/10,(z1-z0)/10))
    def cyl(x,y,z0,z1,d): return T.createCylinderOrCone(P(x,y,z0),d/20,P(x,y,z1),d/20)
    def shift(t): m=adsk.core.Matrix3D.create(); m.translation=V(0,S/10,0); T.transform(t,m)
    def bb(b): q=b.boundingBox; return [v*10 for v in(q.minPoint.x,q.maxPoint.x,q.minPoint.y,q.maxPoint.y,q.minPoint.z,q.maxPoint.z)]
    def swap(old,t): n,a=old.name,old.appearance; new=c.bRepBodies.add(t); old.deleteMe(); new.name=n; new.appearance=a; return new
    risers=[b for b in c.bRepBodies if 'Drive-Side BK12 Riser' in b.name]; assert len(risers)==2 and all(abs(bb(b)[3]-41.5)<.01 for b in risers),'already moved?'
    blocks=[b for b in c.bRepBodies if (lambda m:334.9<=min(abs(m[0]),abs(m[1])) and max(abs(m[0]),abs(m[1]))<=395.1 and m[2]>=1.5 and m[3]<=29.7 and m[4]>=229.9 and m[5]<=273.1)(bb(b))]
    assert len(blocks)==50,len(blocks)      # two BK12s of 25 bodies each
    for r in risers:
        x0,x1=bb(r)[:2]; mid=(x0+x1)/2; f=T.copy(r); g=T.copy(r)
        T.booleanOperation(f,box(x0-1,x1+1,-1,CUT,199,231),B.IntersectionBooleanType); T.booleanOperation(g,box(x0-1,x1+1,CUT,60,199,231),B.IntersectionBooleanType); shift(g)
        T.booleanOperation(f,box(x0,x1,CUT,CUT+S,200,230),B.UnionBooleanType); T.booleanOperation(f,g,B.UnionBooleanType)
        for dx in(-23,23):
            for y in(9.1,22.1): T.booleanOperation(f,cyl(mid+dx,y,220,230,5),B.UnionBooleanType)
        for dx in(-23,23):
            for y in(9.1,22.1): T.booleanOperation(f,cyl(mid+dx,y+S,220,231,5),B.DifferenceBooleanType)
        n=swap(r,f); print(n.name,[round(v,2) for v in bb(n)],'faces',n.faces.count,'volume cm3 %.4f'%n.volume,'solid',n.isSolid)
    for b in blocks: t=T.copy(b); shift(t); swap(b,t)
    print('moved',len(blocks),'BK12 bodies')
