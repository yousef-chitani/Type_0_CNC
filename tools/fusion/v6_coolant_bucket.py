"""Coolant tank as a 20 L lidded bucket (D-509): replaces the 600 x 400 box, its baffles, sock, pump and drain pipe in 'Coolant and sump', and moves the spindle's bucket S05.
Run inside Fusion with Type_0_v6.1 open. WRITE = False only checks; True replaces the bodies of 'Coolant and sump' and exports the strainer STL. Does not save.
Bucket: 285 across the base, 320 across the top, 315 high (Amazon B07NY2GQ1P, read 25 Dec 2026). ASSUMED, not on the page: wall 2, rim and lid 330 across, lid 3 thick.
The coolant bucket must slide out through the side door without moving anything, so S05 stands at the left front. PATH is checked with a 330 circle against every body."""
import math
try: import adsk.core, adsk.fusion
except ImportError: adsk=None
WRITE=False; COMP='Coolant and sump'; STL='D:/Repos/Type_0_CNC/cad/v6/print/Drain_Strainer.stl'
ZS=-591.; H=315.; D0,D1=285.,320.; W=2.; RIM=330.; LID=3.          # shelf top, bucket, lid
DRAIN=(0.,660.); CB=(60.,600.); SB=(-167.,330.)                       # drain, coolant bucket, spindle bucket
SOCK=(101.6,250.); PUMP=(130.,120.,124.); HOLE=65.                   # sock: 4 in ring, 25 cm (Amazon B0CR46M975); pump: an old placeholder, NOT a maker's size
PIPE=(41.,37.,90.,-256.)                                               # drain pipe: outside, inside, top (inside the base), bottom (15 over the lid)
PATH=[CB,(165.,520.),(400.,475.),(600.,430.),(800.,430.)]
U=tuple((CB[k]-DRAIN[k])/math.dist(CB,DRAIN) for k in(0,1))           # from the drain through the bucket's centre: sock on one side, pump on the other
PC=tuple(CB[k]+U[k]*58. for k in(0,1))
R=lambda z:(D0+(D1-D0)*(z-ZS)/H)/2-W                                  # inside radius at height z
ZL=ZS+H; SZ=(ZL-SOCK[1],ZL)

def paper():   # sizes that need no model
    out=[]; ok=lambda n,v,need: out.append('%s %s: %.1f (needs %s)'%('ok  ' if v>=need else 'FAIL',n,v,need))
    ok('sock to bucket wall at the sock bottom',R(SZ[0])-math.dist(DRAIN,CB)-SOCK[0]/2,5)
    ca=[(PC[0]+U[0]*a*PUMP[0]/2-U[1]*b*PUMP[1]/2,PC[1]+U[1]*a*PUMP[0]/2+U[0]*b*PUMP[1]/2) for a in(-1,1) for b in(-1,1)]
    ok('pump corner to bucket wall at the floor',min(R(ZS+W)-math.dist(c,CB) for c in ca),3)
    ok('pump to sock, side by side',math.dist(PC,DRAIN)-PUMP[0]/2-SOCK[0]/2,5)
    ok('between the two buckets, rim to rim',math.dist(CB,SB)-RIM,10)
    ok('coolant bucket to back panel',798-CB[1]-RIM/2,10); ok('S05 to left leg line',SB[0]-RIM/2+337,0); ok('S05 to partition',SB[1]-RIM/2-160,0)
    ok('drain pipe over the lid',PIPE[3]-ZL-LID,5)
    v=z=0
    while v<14e6: v+=math.pi*R(ZS+W+z)**2; z+=1
    out.append('14 L stands %d deep, %d over the pump'%(z,z-PUMP[2])); return out

def run(_c):
    app=adsk.core.Application.get(); assert app.activeDocument.name.startswith('Type_0_v6.1'),app.activeDocument.name
    des=adsk.fusion.Design.cast(app.activeProduct); root=des.rootComponent; T=adsk.fusion.TemporaryBRepManager.get(); BT=adsk.fusion.BooleanTypes
    P=lambda x,y,z:adsk.core.Point3D.create(x/10,y/10,z/10); V=adsk.core.Vector3D.create
    cone=lambda x,y,z0,d0,z1,d1:T.createCylinderOrCone(P(x,y,z0),d0/20,P(x,y,z1),d1/20); rod=lambda x,y,z0,z1,d:cone(x,y,z0,d,z1,d)
    def cut(a,*bs):
        for b in bs: T.booleanOperation(a,b,BT.DifferenceBooleanType)
        return a
    def bucket(c): return cut(cone(*c,ZS,D0,ZL,D1),cone(*c,ZS+W,2*R(ZS+W),ZL,2*R(ZL)))
    lid=lambda c:rod(*c,ZL,ZL+LID,RIM)
    strainer=cut(rod(*DRAIN,107,110,70),*[rod(DRAIN[0]+6.5*n*math.cos(math.tau*k/(6*n)),DRAIN[1]+6.5*n*math.sin(math.tau*k/(6*n)),106,111,4) for n in(1,2,3) for k in range(6*n)],rod(*DRAIN,106,111,4))
    T.booleanOperation(strainer,cut(rod(*DRAIN,97,107,48),rod(*DRAIN,96,108,44)),BT.UnionBooleanType)
    pump=T.createBox(adsk.core.OrientedBoundingBox3D.create(P(*PC,ZS+W+PUMP[2]/2),V(*U,0),V(-U[1],U[0],0),PUMP[0]/10,PUMP[1]/10,PUMP[2]/10))
    B=[('S10 Coolant bucket 20 L, 320 top 285 base 315 high (B07NY2GQ1P)',bucket(CB),'Black'),
       ('S10 Lid, two 65 holes: drain, pump hose and lead',cut(lid(CB),rod(*DRAIN,ZL-1,ZL+LID+1,HOLE),rod(*PC,ZL-1,ZL+LID+1,HOLE)),'Black'),
       ('S10 Filter sock 150 um, 4 in ring, 250 long',cut(rod(*DRAIN,*SZ,SOCK[0]),rod(*DRAIN,SZ[0]+1,SZ[1]+1,SOCK[0]-2)),'Clear'),
       ('S10 Coolant pump, placeholder %g x %g x %g'%PUMP,pump,'Black'),
       ('S10 Drain pipe 41 outside, from 90 to -256',cut(rod(*DRAIN,PIPE[3],PIPE[2],PIPE[0]),rod(*DRAIN,PIPE[3]-1,PIPE[2]+1,PIPE[1])),'Clear'),
       ('S10 Drain strainer, printed PETG',strainer,'Blue'),
       ('S05 Spindle water bucket 20 L, same bucket',bucket(SB),'Blue'),('S05 Lid',lid(SB),'Blue')]
    print('\n'.join(paper()))
    C=next(o.component for o in root.occurrences if o.component.name==COMP); AP={k:next(b.appearance for b in C.bRepBodies if k in b.appearance.name) for k in('Black','Blue','Clear')}
    # solid overlap, new bodies against each other and against every other body
    n=bad=0; others=[(o,b) for o in root.allOccurrences if o.component.name!=COMP for b in o.bRepBodies if b.isSolid]; near=lambda p,q,m=0:all(getattr(p.minPoint,a)-m<getattr(q.maxPoint,a) and getattr(q.minPoint,a)-m<getattr(p.maxPoint,a) for a in 'xyz')
    def vol(a,b):
        t=T.copy(a)
        try: T.booleanOperation(t,T.copy(b),BT.IntersectionBooleanType); return t.volume*1000
        except RuntimeError: return 0.
    for i,(na,a,_) in enumerate(B):
        for nb,b,_ in B[i+1:]:
            n+=1
            if near(a.boundingBox,b.boundingBox) and vol(a,b)>1: print('OVERLAP',na,'/',nb,round(vol(a,b))); bad+=1
        for o,b in others:
            n+=1
            if near(a.boundingBox,b.boundingBox) and vol(a,b)>1: print('OVERLAP',na,'/',o.component.name,b.name,round(vol(a,b))); bad+=1
    # the coolant bucket's way out, as a RIM circle against bounding boxes (the open door and its pull are left out)
    boxes=[(b.name,b.boundingBox) for o,b in others if not b.name.startswith(('Sump door','Pull side'))]+[('S05 bucket',None)]; best=(9e9,'')
    for a,b in zip(PATH,PATH[1:]):
        for k in range(61):
            x,y=(a[j]+(b[j]-a[j])*k/60 for j in(0,1))
            for nm,q in boxes:
                if q is None: d=math.dist((x,y),SB)-RIM
                elif q.minPoint.z*10<ZL+LID and q.maxPoint.z*10>ZS+.5: d=math.hypot(max(q.minPoint.x*10-x,0,x-q.maxPoint.x*10),max(q.minPoint.y*10-y,0,y-q.maxPoint.y*10))-RIM/2
                else: continue
                best=min(best,(d,nm+' at bucket (%.0f, %.0f)'%(x,y)))
    print('checked',n,'pairs; way out, smallest gap %.1f: %s'%best)
    if not WRITE or bad or best[0]<5 or any('FAIL' in l for l in paper()): print('nothing written'); return
    for b in list(C.bRepBodies): b.deleteMe()
    for nm,t,ap in B:
        b=C.bRepBodies.add(t); b.name=nm; b.appearance=AP[ap]
        if 'strainer' in nm: em=des.exportManager; o=em.createSTLExportOptions(b,STL); o.sendToPrintUtility=False; o.meshRefinement=adsk.fusion.MeshRefinementSettings.MeshRefinementHigh; print('STL',em.execute(o))
    print('written',[b.name for b in C.bRepBodies])
if __name__=='__main__': print('\n'.join(paper()))
