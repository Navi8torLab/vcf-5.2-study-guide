"""Draw the VCF workload Edge physical and logical architecture. Requires Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
W,H=3200,2180
im=Image.new("RGB",(W,H),"#f4f7fb"); d=ImageDraw.Draw(im)
navy="#17334b"; muted="#516779"; blue="#1769bd"; green="#147c59"; purple="#7244b4"; orange="#a75515"; teal="#087d8d"; gray="#8797a6"; white="#ffffff"; pale="#eaf2fc"; epale="#e6f5ef"
def font(s,b=False): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans"+("-Bold" if b else "")+".ttf",s)
def txt(x,y,t,s=30,c=navy,b=False,a="lm"): d.text((x,y),t,font=font(s,b),fill=c,anchor=a)
def box(x,y,x2,y2,fill=white,stroke="#cbd7e3",r=24,w=3): d.rounded_rectangle((x,y,x2,y2),radius=r,fill=fill,outline=stroke,width=w)
def line(pts,c,w=7): d.line(pts,fill=c,width=w,joint="curve")
def port(x,y,c): d.rectangle((x-8,y-8,x+8,y+8),fill=white,outline=c,width=4)
def dash(x1,y1,x2,y2,c,w=6):
 import math
 dist=math.hypot(x2-x1,y2-y1)
 for n in range(0,int(dist),27):
  a=n/dist;b=min(n+16,dist)/dist
  line([(x1+(x2-x1)*a,y1+(y2-y1)*a),(x1+(x2-x1)*b,y1+(y2-y1)*b)],c,w)
def arrow(x,y,c):
 d.polygon([(x,y),(x-12,y-18),(x+12,y-18)],fill=c)
def center(x,y,t,s=30,c=navy,b=False): txt(x,y,t,s,c,b,"mm")
txt(75,72,"NSX Edge | Network topology",57,b=True)
txt(75,143,"VCF 5.2  •  Four R760 workload hosts  •  Two Edge VMs  •  Redundant Nexus fabric",33,muted)
# Panels
box(65,205,1545,1990,white,"#cbd7e3",28,3); box(1580,205,3135,1990,white,"#cbd7e3",28,3)
txt(105,260,"PHYSICAL INFRASTRUCTURE",35,b=True)
txt(105,309,"Solid cables only — individual host NICs terminate at ToR ports.",24,muted)
txt(1620,260,"LOGICAL NSX NETWORKING",35,b=True)
txt(1620,309,"BGP sessions and tunnels ride over the physical fabric.",24,muted)
# physical cores (A/B) and switch peer link
for x,n in [(115,"A"),(1145,"B")]:
 box(x,390,x+350,525,"#e8eef6","#96a9bc")
 center(x+175,430,"Nexus Core "+n,29,b=True);center(x+175,476,"vPC domain 10",24,muted)
for y in (438,471):
 line([(465,y),(1145,y)],gray,5);port(465,y,gray);port(1145,y,gray)
center(805,406,"Po1 • 2 members",23,gray,True)
# physical ToR and independent inter-pair links
for a,b in [((200,525),(200,795)),((380,525),(1320,795)),((1230,525),(380,795)),((1410,525),(1410,795))]:
 line([a,b],purple,7)
# bridge at crossover approximate exact intersection (a=380->1320,b=1230->380; t=.47486)
# replace crossing with explicit white gap along first diagonal
line([(785,641),(870,666)],white,22);line([(785,641),(870,666)],purple,7)
for a,b in [((200,525),(200,795)),((380,525),(1320,795)),((1230,525),(380,795)),((1410,525),(1410,795))]: port(*a,purple)
center(805,555,"Po100 • four physical uplinks",26,purple,True)
for x,n,c,f in [(115,"A",blue,pale),(1195,"B",green,epale)]:
 box(x,795,x+300,1670,f,c,22,4)
 center(x+150,835,"Nexus 9K",27,b=True);center(x+150,873,"ToR "+n,33,c,True)
 center(x+150,916,"vPC domain 20",22,muted)
for x in (200,380,1320,1410): port(x,795,purple)
for y in (857,890):
 line([(415,y),(1195,y)],gray,5);port(415,y,gray);port(1195,y,gray)
center(805,826,"ToR Po1 • 2 members",24,gray,True)
# four hosts including Edge VMs as an inner object
for i,y in enumerate((1020,1215,1410,1580),1):
 edge=i<3
 h=150 if edge else 115
 box(560,y-h//2,1050,y+h//2,"#f8fafc","#a7b9cb",15)
 center(805,y-h//2+29,f"R760-0{i}  |  ESXi 8.x",26,b=True)
 if edge:
  box(590,y-12,1020,y+59,"#e4f3e9",green,12)
  center(805,y+23,f"Edge-0{i} VM",29,green,True)
 else:
  center(805,y+13,"Workload VMs",26,muted)
 for a,b,c in [(415,560,blue),(1195,1050,green)]:
  line([(a,y),(b,y)],c,7);port(a,y,c);port(b,y,c)
 txt(395,y,f"Eth1/{i+4}",23,blue,True,"rm");txt(1215,y,f"Eth1/{i+4}",23,green,True)
box(115,1720,1495,1935,"#f0f5fa","#d5e0eb",16)
txt(145,1755,"Edge VM placement",28,b=True)
txt(145,1800,"Edge-01 on R760-01; Edge-02 on R760-02.",27)
txt(145,1841,"Each ESXi host retains two independent physical NIC uplinks.",23,muted)
txt(145,1884,"Edge VM virtual NICs attach to approved vDS port groups.",23,muted)
# right logical cores with labels
for x,n,v in [(1650,"A",251),(2445,"B",252)]:
 box(x,375,x+625,520,"#e8eef6","#96a9bc",18)
 center(x+312,410,f"Core {n}  |  AS 65000",31,b=True)
 center(x+312,453,f"VLAN {v} SVI: 10.52.{v}.1/24",26)
 center(x+312,489,"Upstream routing",22,muted)
# edge boxes with uplink addresses
for x,i in [(1650,1),(2445,2)]:
 box(x,765,x+625,1105,"#eff8f3",green,20,4)
 center(x+312,805,f"Edge-0{i}  |  Tier-0 SR",32,green,True)
 center(x+312,846,"AS 65010 • active/active",25,muted)
 center(x+312,902,f"Uplink A   10.52.251.{10+i}/24",26,orange,True)
 center(x+312,945,f"Uplink B   10.52.252.{10+i}/24",26,orange,True)
 center(x+312,1002,f"Edge TEP  10.52.240.{49+i}/24",27,teal,True)
 center(x+312,1053,f"Mgmt VLAN 100  •  10.52.100.{21+i}/24",25,muted)
# 4 BGP sessions: each edge connects to both cores, using each core's dedicated external VLAN.
# use straight edges with white interruption at diagonal crossing
links=[(1745,520,1745,765),(2180,520,2540,765),(2540,520,2180,765),(2975,520,2975,765)]
for x1,y1,x2,y2 in links: dash(x1,y1,x2,y2,orange,7)
# white bridge to distinguish two crossing logical sessions
line([(2310,610),(2410,678)],white,20); dash(2310,610,2410,678,orange,7)
for x1,y1,x2,y2 in links: port(x1,y1,orange);port(x2,y2,orange)
center(2357,550,"4 eBGP sessions",24,orange,True)
center(1960,583,"VLAN 251",23,orange,True);center(2754,583,"VLAN 252",23,orange,True)
# Edge cluster and TEP underlay
for x in (1962,2757): line([(x,1105),(x,1160)],teal,6)
box(1650,1160,3070,1260,"#e4f5f5",teal,17)
center(2360,1192,"Edge TEP network  |  VLAN 240  |  10.52.240.0/24",31,teal,True)
center(2360,1230,"Gateway 10.52.240.1  •  MTU 9000 example",24,muted)
line([(2360,1260),(2360,1315)],teal,6)
box(1650,1315,3070,1425,"#f1f5fa","#a7b9cb",17)
center(2360,1350,"Nexus L3 underlay • routes between TEP subnets",30,b=True)
center(2360,1392,"Geneve UDP 6081  |  End-to-end transport MTU 9000",25,teal,True)
line([(2360,1425),(2360,1480)],teal,6)
box(1650,1480,3070,1605,"#e4f5f5",teal,17)
center(2360,1515,"ESXi host TEP network  |  VLAN 230  |  10.52.230.0/24",29,teal,True)
center(2360,1554,"R760-01 .50  •  R760-02 .51  •  R760-03 .52  •  R760-04 .53",25)
center(2360,1582,"Gateway 10.52.230.1",22,muted)
line([(2360,1605),(2360,1655)],teal,6)
box(1650,1655,3070,1805,"#eef0fb","#a8abd4",18)
center(2360,1694,"Workload overlay • Segment 172.20.10.0/24",29,b=True)
center(2360,1735,"VMs → Tier-1 / Tier-0 distributed routing → host TEP",26)
center(2360,1774,"North–south traffic reaches an Edge TEP through the underlay",23,muted)
box(1650,1840,3070,1935,"#fff4e8","#e5c6a5",15)
center(2360,1872,"BGP is logical, not a direct Edge-to-core physical cable.",26,orange,True)
center(2360,1908,"External VLANs 251/252 traverse vDS → ESXi NIC → ToR → core.",24,muted)
# footer
for x,c,t in [(80,blue,"Host link to ToR A"),(660,green,"Host link to ToR B"),(1270,purple,"Inter-switch link"),(1840,teal,"TEP / Geneve path"),(2500,orange,"eBGP session (dashed)")]:
 if c==orange: dash(x,2045,x+65,2045,c)
 else: line([(x,2045),(x+65,2045)],c,7)
 txt(x+82,2045,t,24,b=True)
txt(80,2110,"Illustrative design: single TEP per host/Edge shown; IPs, ASNs, redundant gateway implementation and HA mode require release-specific validation.",25,muted)
im.save(Path(__file__).resolve().parent/"13-nsx-edge-network-topology.png")
