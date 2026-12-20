import pathlib,json,math,html
from PIL import Image,ImageDraw
R=pathlib.Path(__file__).resolve().parents[1]; A=R/'assets'; P=json.loads((R/'data/projects.json').read_text()); G=json.loads((R/'data/github.json').read_text()); esc=html.escape
O='#FF6230'; L='#B7F34A'; V='#A78BFA'; W='#F5F3ED'; B='#09090B'
def text(x,y,s,size=24,c=W,weight=400): return f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}">{esc(str(s))}</text>'
def save(name,body,h=360):
 (A/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {h}" role="img"><title>{esc(name)}</title><rect width="1000" height="{h}" fill="{B}"/>'+body+'</svg>')
def header(n,title):return text(30,35,n,16,O,700)+text(30,85,title,40,W,700)+ '<path d="M30 105H970" stroke="#27272A"/>'
body=''.join(f'<path d="M{x} 0V420" stroke="#27272A" opacity=".5"/>' for x in range(0,1000,40))+''.join(f'<path d="M0 {y}H1000" stroke="#27272A" opacity=".5"/>' for y in range(0,420,40))
body+=text(36,45,'FR / INTELLIGENCE LAB — 001',17,O,700)+text(36,155,'FAIZANUR',78,W,900)+text(36,237,'RAHMAN',88,W,900)+text(40,295,'AI / ML ENGINEERING',28,O,700)+text(40,333,'GENERATIVE AI · AGENTIC SYSTEMS · DATA SCIENCE',16,W)+text(40,390,'MODELS / KNOWLEDGE / INTELLIGENT SYSTEMS',14,L)
for i in range(240):
 z=1-2*(i+.5)/240; a=i*2.39996; r=math.sqrt(1-z*z); x=r*math.cos(a); y=r*math.sin(a); d=1+.25*z; body+=f'<circle cx="{780+145*x*d:.2f}" cy="{210+145*y*d:.2f}" r="{1.4+d:.2f}" fill="{[O,V,L][i%3]}" opacity="{.45+.45*d/1.25:.2f}"/>'
for a in [20,65,110,155]:body+=f'<ellipse cx="780" cy="210" rx="190" ry="64" transform="rotate({a} 780 210)" fill="none" stroke="{O}" opacity=".45"/>'
save('hero',body,420)
frames=[]
for k in range(32):
 im=Image.new('RGB',(640,220),B); d=ImageDraw.Draw(im); d.text((18,15),'NEURAL SIGNAL / PROCEDURAL STUDY',fill=W)
 for i in range(180):
  z=1-2*(i+.5)/180; a=i*2.39996+k*math.tau/32; r=math.sqrt(1-z*z); x=r*math.cos(a); y=r*math.sin(a); px=320+90*x; py=115+90*z; rr=1.5+max(0,y)*2; d.ellipse((px-rr,py-rr,px+rr,py+rr),fill=[O,V,L][i%3])
 frames.append(im)
frames[0].save(A/'signal.gif',save_all=True,append_images=frames[1:],duration=90,loop=0,optimize=True);frames[0].save(A/'signal.png')
for i,p in enumerate(P):
 b=header(f'CASE / {i+1:02}',p['name'])+text(30,145,p['domain'],23,O)+text(30,180,p['stack'],17,W); n=len(p['flow']); step=930/n
 for j,label in enumerate(p['flow']):
  x=35+j*step; b+=f'<circle cx="{x+15}" cy="240" r="9" fill="{O if j==0 else L}"/>'+text(x,280,label,14,W)
  if j<n-1:b+=f'<path d="M{x+25} 240H{x+step+5}" stroke="{V}" stroke-dasharray="4 4"/>'
 save('project-'+str(i),b,310)
b=header('DATA / 01','GitHub intelligence')
if G['metrics']:
 for i,(k,v) in enumerate(G['metrics'].items()):b+=text(35+i*320,220,v,76,O,700)+text(35+i*320,255,k.replace('_',' '),17,W)
else:b+=text(35,195,'Awaiting first verified data snapshot',32,W)+text(35,245,'No metrics are estimated or substituted.',20,L)
save('metrics',b,300)
b=header('DATA / 02','Contribution city'); cal=G.get('contributions')
if cal:
 for i,week in enumerate(cal['weeks']):
  for j,day in enumerate(week['contributionDays']):
   x=85+i*15+j*5;y=260+j*9-i*1.5;h=min(100,day['contributionCount']*4);b+=f'<path d="M{x} {y}v{-h-2}l7 -4 7 4v{h+2}l-7 4z" fill="{O if h else "#27272A"}"/><path d="M{x+7} {y+4}v{-h-2}l7 -4v{h+2}z" fill="{L if h else "#18181B"}"/>'
else:b+=text(35,200,'Contribution calendar not yet retrieved',28,W)
save('city',b,350)
b=header('DATA / 03','Language intelligence'); total=sum(G['languages'].values()); x=35
for i,(k,v) in enumerate(sorted(G['languages'].items(),key=lambda x:-x[1])[:8]):
 width=930*v/total;b+=f'<rect x="{x}" y="135" width="{width}" height="55" fill="{[O,L,V,"#71717A"][i%4]}"/>'+text(35+(i%4)*240,230+(i//4)*35,f'{k}: {v/total:.1%}',17,W);x+=width
if not total:b+=text(35,200,'Repository language bytes unavailable',28,W)
save('languages',b,310)
