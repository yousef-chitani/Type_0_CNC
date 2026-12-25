"""Clearance of the cable chain E14 (MHTNC 25 x 77, R75) and its printed supports over full X and Y travel (460 each).

Works from the bounding boxes of every body in Type_0_v6.1 (cad/v6/v61_boxes_2026-12-25.json, read from Fusion 25 Dec 2026),
so a gap is never larger than the real one. Same numbers as tools/fusion/v6_cable_chain.py. Runs in a second, no Fusion needed.
The boxes are from version 9, before the X sensor swap (D-503): the script shifts those bodies itself, so do not refresh the file from version 10.
Not covered: cables inside the chain, sag, the end connectors (no drawing), the wires behind the isolator E34.
"""
import json,math,os,sys
R,H,W=75.0,40.0,96.0
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cad','v6','v61_boxes_2026-12-25.json'),encoding='utf-8'))
OLD={'Body1 (7)','Body1 (8)','Body1 (9)','Body1 (10)','Body1 (11)','Body1 (12)','Body1 (13)','Body1 (14)','Body1 (15)','Body1 (16)','Body26','Body18'}
def rr(a,b):  # gap between two rectangles (u0,u1,z0,z1)
    dx=max(a[0]-b[1],b[0]-a[1],0); dz=max(a[2]-b[3],b[2]-a[3],0); return math.hypot(dx,dz)
def rect_arc(q,c,zc,ro=R+H/2,ri=R-H/2):  # gap from a rectangle to the half ring u<=c
    u0,u1,z0,z1=q; best=1e9; n=9
    if u0>c: # only the ring's two flat ends (they continue as the runs)
        return min(math.hypot(u0-c,max(zc+ri-z1,z0-zc-ro,0)),math.hypot(u0-c,max(zc-ro-z1,z0-zc+ri,0)))
    u1=min(u1,c); near=math.hypot(max(c-u1,0),max(z0-zc,zc-z1,0)); far=max(math.hypot(c-u0,z-zc) for z in(z0,z1))
    if near>ro: return near-ro
    if far<ri: return ri-far
    return 0.0
def gap(q,w,xf,xm,c,zlow,w0,w1):
    zc=zlow+H/2+R; g=min(rr(q,(c,xf,zlow,zlow+H)) if xf>c else 1e9, rr(q,(c,xm,zc+R-H/2,zc+R+H/2)) if xm>c else 1e9, rect_arc(q,c,zc)); d=max(w[0]-w1,w0-w[1],0); return math.hypot(g,d)
def centre(xf,xm,L): return (xf+xm+math.pi*R-L)/2
def sweep(ax,xf,xm0,sgn,travel,L,zlow,w0,w1,groups,N=92):
    res={}
    for i in range(N+1):
        t=travel*i/N; xm=xm0+sgn*t; c=centre(xf,xm,L)
        for (nm,q,mv,off) in groups:
            s=(sgn*t if mv else 0)+off
            u=(q[0]+s,q[1]+s) if ax=='X' else (q[2]+s,q[3]+s); w=(q[2],q[3]) if ax=='X' else (q[0],q[1])
            g=gap((u[0],u[1],q[4],q[5]),w,xf,xm,c,zlow,w0,w1)
            if g<res.get(nm,(1e9,0))[0]: res[nm]=(round(g,1),round(t))
    return sorted(res.items(),key=lambda k:k[1][0])
if __name__=='__main__':
    B=[(d[0][:12]+'|'+d[1],d[3:]) for d in D if not(d[0].startswith('Machine') and d[1] in OLD and (d[3]>400 or d[6]>770 or d[3]<-290))]
    M=lambda n:n.startswith('Machine')
    tr=460.0
    # X chain in the gantry's frame; sensor and chain bracket swap hole pairs, trigger moves with the sensor
    xf,xm0,c0=257.0,-205.0,-208.0; Lx=xf+xm0+math.pi*R-2*c0; w0=696.5
    sens={'M8 NPN-NC Inductive Sensor (1)','Body2 (4)','Body3 (2)','Body1 (17)'}
    G=[]
    for n,q in B:
        s=n.split('|')[1]
        if M(n) and q[3]>640 and q[4]>430 and q[1]<-140: G.append((n+' [carriage]',q,1,-100 if s in sens else 0))
        elif M(n) and q[3]>640 and q[4]>240: G.append((n+' [gantry]',q,0,-100 if s=='Body1 (18)' else 0))
        elif not M(n) and q[5]>300 and q[4]<600: G.append((n,q,0,0))
    r=sweep('X',xf,xm0,1,tr,Lx,360.0,w0,w0+W,G); print('X free length %.1f, loop end at home X %.1f'%(Lx,c0-R-H/2)); [print('  ',a,b) for a,b in r[:9]]
    # Y chain in the ground frame
    yf,ym0,x0=626.5,526.5,423.0; ymn=ym0-tr; Ly=yf+ymn+math.pi*R-2*(ymn-2.5)
    G=[]
    for n,q in B:
        if q[1]<380: continue
        if M(n) and q[3]>510 and q[4]>205: G.append((n+' [moving]',q,1,0))
        else: G.append((n,q,0,0))
    r=sweep('Y',yf,ym0,-1,tr,Ly,130.0,x0,x0+W,G); print('Y free length %.1f, front end of loop Y %.1f; both %.0f'%(Ly,ymn-2.5-R-H/2,Lx+Ly)); [print('  ',a,b) for a,b in r[:14]]
    # Supports, as plain boxes (x0,x1,y0,y1,z0,z1) and what they move with
    def sup(u0,u1,uh,f,out,zt,ax,up=True,h=15,th=10):
        b=[(u0,u1,f,out,zt-th,zt),(uh-h,uh+h,f,f+5,*((zt-th,zt+34.3) if up else (zt-40,zt)))]
        if not up: b.append((uh-h,uh+h,f,f+80,zt-40,zt))
        return b if ax=='X' else [(q[2],q[3],q[0],q[1],q[4],q[5]) for q in b]
    S={'X fixed end':(sup(257,302,285,676.5,792.5,360,'X'),'g'),'X middle':(sup(-9,9,0,676.5,792.5,360,'X',h=9),'g'),'X left':(sup(-199,-181,-190,676.5,792.5,360,'X',h=9),'g'),
       'X moving end':(sup(-205,-160,-185,676.5,792.5,510,'X',up=False,th=6),'c'),'Y fixed end':(sup(626.5,671.5,641.5,405,519,130,'Y'),'e'),
       'Y front':(sup(32.5,50.5,41.5,405,519,130,'Y',h=9),'e'),'Y middle':(sup(332.5,350.5,341.5,405,519,130,'Y',h=9),'e'),'Y moving end':(sup(526.5,571.5,541.5,405,519,280,'Y',up=False,th=6),'g')}
    host={'X fixed end':'XGantry','X middle':'XGantry','X left':'XGantry','X moving end':'Back_Wall','Y fixed end':'YFrame Tubing (1)','Y front':'YFrame Tubing (1)','Y middle':'YFrame Tubing (1)','Y moving end':'Body1 (80)'}
    def frame(n,q):  # c = X carriage, g = gantry, e = ground
        if not M(n): return 'e'
        if q[4]>405 and q[1]<-140 and q[3]>390: return 'c'
        return 'g' if q[4]>205 and q[3]>480 else 'e'
    print('Supports, smallest gap to anything else (own host and screws left out):')
    for k,(bs,fr) in S.items():
        best=(1e9,)
        for n,q in B:
            s=n.split('|')[1]
            if host[k] in n or s.startswith(('Body2 (35)','Body1 (91)','Body3 (27)','Body4 (25)')): continue
            f2=frame(n,q); off=-100 if s in sens or s=='Body1 (18)' else 0
            xs=[tr*i/46 for i in range(47)] if ('c' in (fr,f2) and fr!=f2) else [0]; ys=[-tr*i/46 for i in range(47)] if ('e' in (fr,f2) and fr!=f2) else [0]
            for b in bs:
                # distance along each axis; sweep the relative motion
                dz=max(b[4]-q[5],q[4]-b[5],0)
                if dz>best[0]: continue
                for x in xs:
                    sx=x if fr=='c' else -x if f2=='c' else 0; dx=max(b[0]+sx-(q[1]+off),q[0]+off-b[1]-sx,0)
                    if math.hypot(dx,dz)>=best[0]: continue
                    for y in ys:
                        sy=y if f2=='e' else -y; dy=max(b[2]+sy-q[3],q[2]-b[3]-sy,0); d=math.sqrt(dx*dx+dy*dy+dz*dz)
                        if d<best[0]: best=(round(d,1),n,'X travel %d'%x,'Y travel %d'%-y)
        print('  ',k,best)
