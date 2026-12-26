"""Regenerate docs/phase1-bom.xlsx from docs/bom.csv. Run from the repo root: python tools/gen_phase1_xlsx.py (then recalc in LibreOffice/Excel)."""
import re
from urllib.parse import urlparse
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from bom_orders import ORDERS, TARGET, load
rows=sorted(load(),key=lambda r:(r['order'] or 'z',))  # orders 1 to 8, bought, nothing to buy
URL=re.compile(r'https?://[^\s,;)]+')
NAMES={'aliexpress.com':'AliExpress','ebay.co.uk':'eBay UK','ebay.de':'eBay DE','ebay.com':'eBay','omc-stepperonline.com':'StepperOnline','store.mesanet.com':'Mesa store','eusurplus.com':'EuSurplus','aluminiumwarehouse.co.uk':'Aluminium Warehouse','rapidonline.com':'Rapid','diy.com':'B&Q','wickes.co.uk':'Wickes','screwfix.com':'Screwfix','toolstation.com':'Toolstation','themetalstore.co.uk':'The Metal Store','easycomposites.co.uk':'Easy Composites','ecfibreglasssupplies.co.uk':'EC Fibreglass','gclproducts.co.uk':'GCL','hancockandbrown.com':'Hancock & Brown','valentineclays.co.uk':'Valentine Clays','rdgtools.co.uk':'RDG Tools','alibaba.com':'Alibaba','google.com':'Search'}
def label(u):
    h=urlparse(u).netloc.replace('www.','').replace('uk.','')
    return NAMES.get(h,h)
F=lambda **k: Font(name="Arial", **k)
wb=Workbook(); ws=wb.active; ws.title="Parts"
ws.append(["Type 0 CNC: parts list by order (work area 400 × 250)"]); ws["A1"].font=F(bold=True,size=14)
ws.append(["Blue = price read from a live page or given by the owner. Yellow columns are for you: Bought? (Y/N) and Actual paid £ (e.g. Y and 61.20). Links: click to open."]); ws["A2"].font=F(italic=True,size=9)
ws.append([])
hdr=["ID","Order","Stage","Subsystem","Item","Qty","Unit","Specification","Price as listed","Line £","Link","Link 2","Link 3","Notes","Date checked","Bought? (Y/N)","Actual paid £"]
ws.append(hdr); hr=4
for c in range(1,len(hdr)+1):
    cell=ws.cell(row=hr,column=c); cell.font=F(bold=True,color="FFFFFF"); cell.fill=PatternFill("solid",fgColor="2C3E50"); cell.alignment=Alignment(wrap_text=True,vertical="center")
yellow=PatternFill("solid",fgColor="FFF2B3"); thin=Side(style="thin",color="DDDDDD")
start=hr+1
for i,r in enumerate(rows):
    rr=start+i; urls=[]
    for u in ([r['link']] if r['link'] else [])+URL.findall(r['notes'])+URL.findall(r['price_listed']):
        u=u.rstrip('.')
        if u not in urls: urls.append(u)
    notes=URL.sub('',r['notes']).replace(' :',':').replace('  ',' ').strip(' .:')
    vals=[r['id'],int(r['order']) if r['order'].isdigit() else r['order'],r['stage'],r['subsystem'],r['item'],int(r['qty']) if r['qty'].isdigit() else r['qty'],r['unit'],r['specification'],r['price_listed'],float(r['price_gbp']) if r['price_gbp'] else None,None,None,None,notes,r['date_checked'],None,None]
    for c,v in enumerate(vals,1):
        cell=ws.cell(row=rr,column=c,value=v); cell.font=F(size=9); cell.alignment=Alignment(wrap_text=True,vertical="top"); cell.border=Border(bottom=thin)
    for k,u in enumerate(urls[:3]):
        c=ws.cell(row=rr,column=11+k,value=f'=HYPERLINK("{u}","{label(u)}")'); c.hyperlink=u; c.font=F(size=9,color="0563C1",underline="single")
    if not urls: ws.cell(row=rr,column=11,value="owner / DIY / included").font=F(size=9,italic=True,color="888888")
    ws.cell(row=rr,column=10).font=F(size=9,color="0000FF"); ws.cell(row=rr,column=10).number_format='£#,##0.00;(£#,##0.00);"-"'
    for c in (16,17): ws.cell(row=rr,column=c).fill=yellow
    ws.cell(row=rr,column=17).number_format='£#,##0.00;(£#,##0.00);"-"'
end=start+len(rows)-1; tr=end+2
def put(r,c,v,bold=False,fmt='£#,##0.00',col=None):
    cell=ws.cell(row=r,column=c,value=v); cell.font=F(bold=bold,color=col) if col else F(bold=bold); cell.number_format=fmt
put(tr,9,"Total, all orders",True); put(tr,10,f"=SUM(J{start}:J{end})",True); put(tr,17,f"=SUM(Q{start}:Q{end})",True)
put(tr+1,9,"Target (D-468)"); put(tr+1,10,TARGET,col="0000FF")
put(tr+2,9,"Remaining",True); put(tr+2,10,f"=J{tr+1}-J{tr}",True,'£#,##0.00;(£#,##0.00)')
put(tr+3,9,"Bought so far (lines marked Y)"); put(tr+3,10,f'=SUMIF(P{start}:P{end},"Y",J{start}:J{end})')
for i,w in enumerate([6,8,14,12,30,6,10,40,34,11,16,16,16,40,11,10,12],1): ws.column_dimensions[get_column_letter(i)].width=w
ws.freeze_panes="F5"; ws.auto_filter.ref=f"A{hr}:Q{end}"
s=wb.create_sheet("Summary"); s.append(["Order","Week","What","Line £","Actual paid £"])
for c in range(1,6): s.cell(row=1,column=c).font=F(bold=True)
groups=[(int(n),w,what) for n,(w,what) in ORDERS.items()]+[("bought","","Bought already")]
for i,(g,w,what) in enumerate(groups,2):
    for c,v in ((1,g),(2,w),(3,what)): s.cell(row=i,column=c,value=v).font=F()
    for c,L in ((4,'J'),(5,'Q')):
        x=s.cell(row=i,column=c,value=f"=SUMIF(Parts!B{start}:B{end},A{i},Parts!{L}{start}:{L}{end})"); x.font=F(color="008000"); x.number_format='£#,##0.00;(£#,##0.00);"-"'
n=len(groups)+1
s.cell(row=n+1,column=1,value="Total").font=F(bold=True)
for c,L in ((4,'D'),(5,'E')):
    x=s.cell(row=n+1,column=c,value=f"=SUM({L}2:{L}{n})"); x.font=F(bold=True); x.number_format='£#,##0.00'
for c,w in (('A',10),('B',24),('C',48),('D',14),('E',14)): s.column_dimensions[c].width=w
wb.save('docs/phase1-bom.xlsx')
