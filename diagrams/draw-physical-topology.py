"""Render the physical topology from the repository's example cabling matrix.
Requires Pillow and DejaVu Sans. Port locations are schematic, not faceplate layouts.
"""
from pathlib import Path
import csv
from PIL import Image, ImageDraw, ImageFont
root=Path(__file__).resolve().parent
rows=list(csv.DictReader((root.parent/'examples/cabling.csv').open()))
W,H=2500,1980
im=Image.new('RGB',(W,H),'#f7f9fc'); d=ImageDraw.Draw(im)
navy='#16334c'; blue='#1768bd'; green='#13805d'; purple='#7446b5'; gray='#697c8f'; white='#ffffff'
def font(s,b=False): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',s)
def txt(x,y,t,s=28,c=navy,b=False,anchor='lm'): d.text((x,y),t,font=font(s,b),fill=c,anchor=anchor)
def box(x,y,x2,y2,fill=white,stroke='#ccd7e3',r=18,width=3): d.rounded_rectangle((x,y,x2,y2),radius=r,fill=fill,outline=stroke,width=width)
def line(points,c,width=6): d.line(points,fill=c,width=width,joint='curve')
def port(x,y,c): d.rectangle((x-10,y-10,x+10,y+10),fill=white,outline=c,width=5)
txt(65,67,'VCF 5.2 | Physical infrastructure topology',49,b=True)
txt(65,125,'8 ESXi hosts • 2 Nexus ToRs • 2 Nexus core switches',30,gray)
# Core pair and ToR panels
for x,name in [(125,'Core A'),(1935,'Core B')]:
 box(x,190,x+440,350,'#e8eef6','#839bb4')
 txt(x+220,230,'Cisco Nexus '+name,30,b=True,anchor='mm')
 txt(x+220,278,'vPC domain 10',25,gray,anchor='mm')
# Both physical core peer links
for y in (242,282):
 line([(565,y),(1935,y)],gray,6); port(565,y,gray); port(1935,y,gray)
txt(1250,203,'Core peer-link • Po1 | 2 members',27,gray,True,anchor='mm')
# Four physical uplink members, unique connector points
uplinks=[((230,350),(230,650),'U11'),((460,350),(2040,650),'U21'),((2040,350),(460,650),'U12'),((2270,350),(2270,650),'U22')]
# first draw lines, then crossing bridge by overpainting one diagonal
for a,b,_ in uplinks: line([a,b],purple,8)
# exact center intersection with white underlay, then re-render diagonal crossing segment
line([(1194,489),(1306,511)],'#f7f9fc',24); line([(1194,489),(1306,511)],purple,8)
for a,b,_ in uplinks: port(*a,purple); port(*b,purple)
# label links near endpoints with clear offset
for x,y,label in [(255,420,'U11'),(520,380,'U21'),(1980,380,'U12'),(2245,420,'U22')]:
 txt(x,y,label,22,purple,True,anchor='mm')
txt(1250,367,'Po100 • double-sided vPC • four physical links',27,purple,True,anchor='mm')
# ToR panels
for x,name,c in [(65,'ToR A',blue),(1940,'ToR B',green)]:
 box(x,650,x+495,1720,'#eaf2fc' if c==blue else '#e9f5f0',c,22,4)
 txt(x+247,692,'Cisco Nexus 9K',30,b=True,anchor='mm');txt(x+247,734,name,40,c,True,anchor='mm');txt(x+247,778,'vPC domain 20',24,gray,anchor='mm')
for a,b,_ in uplinks: port(*b,purple)
# Domain backgrounds
box(850,805,1650,1242,'#edf4fb','#c3d5ea')
box(850,1250,1650,1700,'#edf7f1','#bcdccd')
txt(1250,833,'MANAGEMENT DOMAIN • 4 × Dell R660',25,b=True,anchor='mm')
txt(1250,1280,'WORKLOAD DOMAIN • 4 × Dell R760',25,b=True,anchor='mm')
hosts=[row['device_a'] for row in rows if row['device_a'].startswith('R') and row['device_b']=='ToR-A']
ys=[885,990,1095,1200,1340,1445,1550,1655]
# Each host NIC connects directly to a unique ToR port, no shared path or crossing.
for host,y in zip(hosts,ys):
 # top/bottom row fits inside group
 box(925,y-34,1575,y+34,white,'#a2b5c7',12)
 txt(1250,y,host+'  |  ESXi 8.x',28,b=True,anchor='mm')
 for tor,x1,x2,c,nic,align in [('ToR-A',560,925,blue,'NIC 1','rm'),('ToR-B',1940,1575,green,'NIC 2','lm')]:
  link=next(row for row in rows if row['device_a']==host and row['device_b']==tor)
  line([(x1,y),(x2,y)],c,7);port(x1,y,c);port(x2,y,c)
  txt(x1-26 if tor=='ToR-A' else x1+26,y,link['port_b'],25,c,True,anchor=align)
  txt((x1+x2)//2,y-19,link['cable_id']+'  •  '+nic,22,c,anchor='ms')
# ToR peer links: straight, independent physical members above all host connections.
for y in (718,758):
 line([(560,y),(1940,y)],gray,6); port(560,y,gray); port(1940,y,gray)
txt(1250,680,'ToR peer-link • Po1 | 2 physical members',27,gray,True,anchor='mm')
# footer legend
box(65,1740,2435,1930,white,'#ccd7e3',18)
for x,c,t in [(100,blue,'ToR A host cable'),(680,green,'ToR B host cable'),(1260,purple,'Core uplink member'),(1840,gray,'Peer-link member')]:
 line([(x,1784),(x+65,1784)],c,7);txt(x+85,1784,t,25,b=True)
txt(100,1840,'16 independent host trunks: 8 to ToR A + 8 to ToR B. Host NIC teaming, not LACP.',27,b=True)
txt(100,1887,'Example port assignments match cabling.csv. Switch ports are schematic; separate keepalive and iDRAC networks omitted.',23,gray)
im.save(root/'03-physical-overview.png')
