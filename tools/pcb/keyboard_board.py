"""Key board for the HMI console: one 4 x 5 MX switch board; three side by side make the 12 x 5 keyboard (23 Dec 2026).
Run with KiCad's own Python: "C:/Program Files/KiCad/10.0/bin/python.exe" tools/pcb/keyboard_board.py
Writes cad/pcb/keyboard-4x5/type0-keys.kicad_pcb, runs KiCad's design rule check, then exports the JLCPCB zip and pictures.
Circuit: column -> switch, switch -> diode anode (A), diode cathode (stripe, K) -> row (QMK "COL2ROW").
Re-running overwrites the board file: edit it here, or stop using this script once it is edited in KiCad."""
import os, sys, json, glob, subprocess, zipfile, pcbnew as pn
BIN=os.path.dirname(sys.executable); FP=os.path.join(BIN,'..','share','kicad','footprints')
OUT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','cad','pcb','keyboard-4x5')); os.makedirs(OUT,exist_ok=True); PCB=os.path.join(OUT,'type0-keys.kicad_pcb')
P=19.05; NX,NY=4,5; X0=Y0=9.275; BW=NX*P-.5; BH=NY*P-.5; OX=OY=50
V=lambda x,y:pn.VECTOR2I(pn.FromMM(OX+x),pn.FromMM(OY+BH-y))         # y up here, down in KiCad
b=pn.BOARD(); nets={}
def net(n):
    if n not in nets: nets[n]=pn.NETINFO_ITEM(b,n); b.Add(nets[n])
    return nets[n]
def tr(l,n,*q):
    for a,c in zip(q,q[1:]):
        t=pn.PCB_TRACK(b); t.SetStart(V(*a)); t.SetEnd(V(*c)); t.SetWidth(pn.FromMM(.4)); t.SetLayer(l); t.SetNet(net(n)); b.Add(t)
def part(lib,name,ref,x,y,**pads):
    f=pn.FootprintLoad(os.path.join(FP,lib+'.pretty'),name); assert f,name
    f.SetReference(ref); b.Add(f); f.SetPosition(V(x,y)); f.Reference().SetVisible(False); f.Value().SetVisible(False)
    for p in f.Pads():
        if p.GetNumber(): p.SetNet(net(pads['p'+p.GetNumber()]))
    return f
def wire(ref,x,y,n,d):
    f=pn.FOOTPRINT(b); f.SetReference(ref); f.Reference().SetVisible(False); f.Value().SetVisible(False); f.SetAttributes(pn.FP_THROUGH_HOLE|pn.FP_EXCLUDE_FROM_BOM)
    p=pn.PAD(f); p.SetNumber('1'); p.SetAttribute(pn.PAD_ATTRIB_PTH); p.SetShape(pn.PAD_SHAPE_CIRCLE); p.SetSize(pn.VECTOR2I(pn.FromMM(d),pn.FromMM(d))); p.SetDrillSize(pn.VECTOR2I(pn.FromMM(.9),pn.FromMM(.9))); p.SetLayerSet(pn.PAD.PTHMask())
    f.Add(p); b.Add(f); f.SetPosition(V(x,y)); p.SetNet(net(n))
def text(s,x,y,h=1.):
    t=pn.PCB_TEXT(b); t.SetText(s); t.SetPosition(V(x,y)); t.SetLayer(pn.F_SilkS); t.SetTextSize(pn.VECTOR2I(pn.FromMM(h),pn.FromMM(h))); t.SetTextThickness(pn.FromMM(.15)); b.Add(t)
F,B=pn.F_Cu,pn.B_Cu
for i in range(NX):
    cx=X0+i*P; tx=cx-3.1; top=Y0+(NY-1)*P+7.95; c='COL%d'%(i+1)
    tr(F,c,(tx,Y0+2.54),(tx,top)); wire('C%d'%(i+1),tx,top,c,1.6); text('C%d'%(i+1),tx+2,top)
    for j in range(NY):
        cy=Y0+j*P; r,m='ROW%d'%(NY-j),'KEY%d_%d'%(NY-j,i+1); k=(NY-1-j)*NX+i+1
        part('Button_Switch_Keyboard','SW_Cherry_MX_1.00u_PCB','SW%d'%k,cx+2.54,cy+5.08,p1=m,p2=c)
        part('Diode_THT','D_DO-35_SOD27_P7.62mm_Horizontal','D%d'%k,cx-1.7,cy-7.9,p1=r,p2=m)
        tr(F,c,(cx-3.81,cy+2.54),(tx,cy+2.54)); tr(F,m,(cx+2.54,cy+5.08),(cx+6.6,cy+1.02),(cx+6.6,cy-7.22),(cx+5.92,cy-7.9)); tr(B,r,(cx-1.7,cy-7.9),(cx-1.7,cy-6.3))
for j in range(NY):
    y=Y0+j*P; n='ROW%d'%(NY-j); xl,xr=1.3,BW-1.3
    wire('RL%d'%(NY-j),xl,y-7.9,n,1.5); wire('RR%d'%(NY-j),xr,y-7.9,n,1.5); tr(B,n,(xl,y-7.9),(xl,y-6.3),(xr,y-6.3),(xr,y-7.9)); text('R%d'%(NY-j),3.4,y-7.9)
q=[(0,0),(BW,0),(BW,BH),(0,BH),(0,0)]
for a,c in zip(q,q[1:]):
    s=pn.PCB_SHAPE(b,pn.SHAPE_T_SEGMENT); s.SetStart(V(*a)); s.SetEnd(V(*c)); s.SetLayer(pn.Edge_Cuts); s.SetWidth(pn.FromMM(.1)); b.Add(s)
pn.SaveBoard(PCB,b)
def cli(*a):
    r=subprocess.run([os.path.join(BIN,'kicad-cli.exe'),'pcb',*a],capture_output=True,text=True)
    if r.returncode: print(r.stdout[-600:],r.stderr[-600:]); sys.exit('kicad-cli failed: '+' '.join(a[:2]))
rep=os.path.join(OUT,'drc.json'); cli('drc','--format','json','--severity-all','-o',rep,PCB); d=json.load(open(rep,encoding='utf8')); cnt={}
for v in d['violations']: cnt.setdefault((v['severity'],v['type']),[]).append(v)
for (s,t),v in sorted(cnt.items()): print(s,t,len(v),'|',v[0]['description'],'|',[(i['description'][:60],i.get('pos')) for i in v[0]['items']][:2])
err=sum(v['severity']=='error' for v in d['violations']); print('board %.2f x %.2f mm, %d nets | rule errors %d, warnings %d, unconnected %d'%(BW,BH,len(nets),err,len(d['violations'])-err,len(d['unconnected_items'])))
if err or d['unconnected_items']: sys.exit('BOARD CHECK FAILED: no factory files written')
g=os.path.join(OUT,'gerbers'); os.makedirs(g,exist_ok=True); [os.remove(f) for f in glob.glob(g+'/*')]
cli('export','gerbers','-o',g+os.sep,'-l','F.Cu,B.Cu,F.Mask,B.Mask,F.SilkS,B.SilkS,Edge.Cuts',PCB); cli('export','drill','-o',g+os.sep,'--excellon-separate-th',PCB)
with zipfile.ZipFile(os.path.join(OUT,'type0-keys.zip'),'w',zipfile.ZIP_DEFLATED) as z: [z.write(f,os.path.basename(f)) for f in sorted(glob.glob(g+'/*'))]
for s in('top','bottom'): cli('render','--side',s,'-w','1100','--height','1300','--background','opaque','-o',os.path.join(OUT,'type0-keys-%s.png'%s),PCB)
print('files',[os.path.basename(f) for f in glob.glob(g+'/*')])
