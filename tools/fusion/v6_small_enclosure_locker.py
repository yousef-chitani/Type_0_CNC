"""Concept sketch: tool locker with a sloped lid over the low right bay (23 Dec 2026, not approved). Run inside Fusion AFTER
v6_small_enclosure_console.py, with that unsaved sketch document active. Re-runnable; hide or delete its component to undo."""
import adsk.core, adsk.fusion, math
OPEN=0   # 1 = drawn open
TH1=40.    # open position, degrees up from level; the struts' full length stops it here (hatchback, owner, 23 Dec 2026)
# Gas strut: UES GS235-050N x 2 (235 between ball centres, stroke 85, rod 6, tube 15, 10 mm balls, 50 N; catalogue). End fittings drawn approximately.
FIX=(24.,-50.); SL=216.; HB=14.   # ball on the post (x, z from the hinge pin); ball on the lid: along it, and in from its inner face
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
    lid=slab(3,L,-100,810,0,3,TH); u,n=fr(TH); HY=(0.,710.)
    for y in HY:
        for d in(-7,7): T.booleanOperation(lid,T.createCylinderOrCone(P((PX+u[0]*10+n[0]*3)/10,(y+d)/10,(PZ+u[1]*10+n[1]*3)/10),.275,P((PX+u[0]*10+n[0]*9)/10,(y+d)/10,(PZ+u[1]*10+n[1]*9)/10),.275),adsk.fusion.BooleanTypes.DifferenceBooleanType)
    for y in(-86.,796.):                             # M5 for the strut brackets
        for k in(SL-19,SL+19): T.booleanOperation(lid,T.createCylinderOrCone(P((PX+u[0]*k+n[0]*3)/10,y/10,(PZ+u[1]*k+n[1]*3)/10),.275,P((PX+u[0]*k+n[0]*9)/10,y/10,(PZ+u[1]*k+n[1]*9)/10),.275),adsk.fusion.BooleanTypes.DifferenceBooleanType)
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
    # Struts: one inside each end, between the corner post's slot and the lid, on printed brackets
    cyl=lambda a,b,d:T.createCylinderOrCone(P(*[v/10 for v in a]),d/20,P(*[v/10 for v in b]),d/20); U=BT.UnionBooleanType; D_=BT.DifferenceBooleanType
    lp=lambda s_,h:(PX+u[0]*s_+n[0]*(4.5+h),PZ+u[1]*s_+n[1]*(4.5+h)); A=(PX+FIX[0],PZ+FIX[1]); B=lp(SL,-HB); d=math.hypot(B[0]-A[0],B[1]-A[1]); e=((B[0]-A[0])/d,(B[1]-A[1])/d)
    wb=lambda x0,x1,y0,y1,z0,z1:T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/20,(y0+y1)/20,(z0+z1)/20),V(1,0,0),V(0,1,0),(x1-x0)/10,(y1-y0)/10,(z1-z0)/10))
    for g,nm in((lambda y:y,'front'),(lambda y:710-y,'back')):
        Y=lambda a,b:sorted((g(a),g(b))); yb=g(-73.); at=lambda q,k:(A[0]+e[0]*k,yb,A[1]+e[1]*k)
        web=lambda c:cyl((c[0],g(-92.),c[1]),(c[0],g(-80.),c[1]),18)
        stud=lambda c:cyl((c[0],g(-93.),c[1]),(c[0],g(-79.),c[1]),6.4)
        pb=wb(345,A[0],*Y(-92,-80),A[1]-9,A[1]+9); T.booleanOperation(pb,web(A),U); T.booleanOperation(pb,wb(345,351,*Y(-95,-80),A[1]-28,A[1]+28),U); T.booleanOperation(pb,stud(A),D_)
        for k in(-19,19): T.booleanOperation(pb,cyl((344,g(-90.),A[1]+k),(352,g(-90.),A[1]+k),5.5),D_)
        add(pb,'Strut bracket on the post, PETG, '+nm,black)
        lb=slab(SL-9,SL+9,*Y(-92,-80),-HB,0,TH); T.booleanOperation(lb,web(B),U); T.booleanOperation(lb,slab(SL-28,SL+28,*Y(-92,-80),-5,0,TH),U); T.booleanOperation(lb,stud(B),D_)
        for k in(-19,19):
            a_,b_=lp(SL+k,-6),lp(SL+k,1); h_=cyl((a_[0],g(-86.),a_[1]),(b_[0],g(-86.),b_[1]),5.5); T.booleanOperation(lb,h_,D_)
        add(lb,'Strut bracket under the lid, PETG, '+nm,black)
        for c,w in((A,'post'),(B,'lid')):
            t=cyl((c[0],g(-92.),c[1]),(c[0],g(-73.),c[1]),6); T.booleanOperation(t,T.createSphere(P(c[0]/10,yb/10,c[1]/10),.5),U); add(t,'Ball stud 10 mm, %s, %s'%(w,nm),src.appearance)
        tube=cyl(at(A,22),at(A,128),15); add(tube,'Gas strut GS235-050N tube 15, '+nm,black); add(cyl(at(A,128),at(A,d-18),6),'Gas strut rod 6, '+nm,src.appearance)
        for k0,k1,c in((0,22,A),(d-18,d,B)):
            t=cyl(at(A,k0),at(A,k1),10); T.booleanOperation(t,cyl((c[0],yb-6,c[1]),(c[0],yb+6,c[1]),14),U); T.booleanOperation(t,T.createSphere(P(c[0]/10,yb/10,c[1]/10),.5),D_); T.booleanOperation(t,cyl((c[0],g(-80.),c[1]),(c[0],yb,c[1]),7),D_); add(t,'Strut end socket (approx), '+nm,black)
    print('strut length %.1f (150 to 235)'%d)
    for y,nm in ((80.8,'back'),(-9.8,'front')):
        end=T.createBox(adsk.core.OrientedBoundingBox3D.create(P(47.75,y,71.7),V(1,0,0),V(0,1,0),26.5,.4,35.4))
        T.booleanOperation(end,slab(-300,L+300,-200,900,0,600),adsk.fusion.BooleanTypes.DifferenceBooleanType); add(end,'Locker %s, 3 mm ACM triangle'%nm,white)
    print('lid 910 x %.0f, slope %.1f deg, swings %.0f deg, mass about %.1f kg (3.8 kg/m2), top edge open at Z %.0f'%(L-3,-TH0,TH1-TH0,.91*(L-3)/1000*3.8,PZ+L*fr(TH1)[0][1]))
