"""Build the extended profile from the original artwork."""
from pathlib import Path
from math import sin, cos, pi
import re
A=Path(__file__).resolve().parents[1]/'assets'
def read(name):
    return (A/(name+'.svg')).read_text(encoding='utf8')
def save(name,s):
    (A/(name+'.svg')).write_text(s,encoding='utf8')
def line(d,color,width=1,opacity=1,extra=''):
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" opacity="{opacity}" fill="none" {extra}/>'
def dot(x,y,r,c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def path(points):
    return 'M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in points)
def label(x,y,s,size,c='#f3faff',weight=400):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{weight}" font-family="Arial,sans-serif">{s}</text>'
mint,gold,violet='#5EEAD4','#FBBF24','#B499FF'
style="""<style>
.pulse{animation:glide 7s linear infinite;stroke-dasharray:64 1350}
@keyframes glide{to{stroke-dashoffset:-1414}}
.hover{animation:hover 5s ease-in-out infinite}
@keyframes hover{50%{transform:translateY(-9px)}}
.sweep{animation:sweep 4s ease-in-out infinite}
@keyframes sweep{50%{transform:translateY(116px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""
# Perspective wire surface behind the original orbit and type.
hero=read('hero').replace('<g opacity="0">','<g opacity="1">')
def surface(i,j):
    x=i*10
    return x,304+(.12*j*j)+(.5+.5*cos(x*pi/600))*(32*sin(x/90+j*.13)+14*cos(x/42-j*.09))
mesh=style+'<clipPath id="land"><rect width="1200" height="440" rx="20"/></clipPath><g clip-path="url(#land)">'
for j in range(35):
    d=path(surface(i,j) for i in range(121))
    mesh+=line(d,mint if j<18 else violet,.85,.24)
    if j%7==0:
        mesh+=line(d,'#bbfff9',1.6,.85,f'class="pulse" style="animation-delay:-{j*.21}s"')
for i in range(0,121,2):
    mesh+=line(path(surface(i,j) for j in range(35)),mint,.6,.17)
hero=hero.replace('<rect x="1" y="1"',mesh+'</g><rect x="1" y="1"').replace('font-size="11"','font-size="14"')
hero=hero.replace('models for the weakest edge','models that run on phones').replace("APIs that don&#x27;t break","REST APIs for mobile apps")
save('horizon',hero)
# Reuse the floating silicon assembly without the name or background.
chip=read('silicon')
defs=chip.split('<defs>')[1].split('</defs>')[0].replace('text{font-family:Arial,sans-serif;fill:#f6f8ff}','')
body=chip.split('<g transform="translate(930 220)">')[1].split('<g transform="translate(66')[0].strip()[:-4]
boot=read('boot').replace('height="30" width="0"','height="30" width="960"')
save('console',boot.replace('</defs>',defs+'</defs>').replace('</svg>',f'<g transform="translate(730 181) scale(.68)">{body}</g></svg>'))
# Three project illustrations.
s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 412">'+style
for i,(name,color,copy,tools) in enumerate([
 ('NightGuard',mint,['Detect events in live video','with YOLO and OpenCV.'],'Python   /   Spring Boot'),
 ('UrbanPulse',gold,['Report local issues from','an Android phone.'],'Kotlin   /   Spring Boot   /   PostgreSQL'),
 ('ML Toolkits',violet,['Open-source tools for training','and evaluating ML models.'],'Python   /   PyTorch')]):
    s+=f'<g transform="translate({408*i} 0)"><rect width="384" height="410" rx="20" fill="#0c1422"/><radialGradient id="glow{i}"><stop stop-color="{color}" stop-opacity=".25"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient><ellipse cx="192" cy="126" rx="190" ry="120" fill="url(#glow{i})"/>'
    s+=label(24,34,'0'+str(i+1),16,color,700)+label(276,34,'BUILDING' if i<2 else 'ONGOING',15,color,700)
    if i==0:
        for k in range(9):
            s+=line(path((192+107*cos(a*pi/60),126+59*sin(a*pi/60)*(k-4)/4) for a in range(121)),color,1,.32)
        for rad in [46,36,18]:
            s+=f'<circle cx="192" cy="126" r="{rad}" stroke="{color}" fill="#0b202a" stroke-width="2"/>'
        s+=dot(192,126,12,color)+dot(205,108,5,'white')
        s+=line('M68 86V61H93 M291 61H316V86 M68 166V191H93 M291 191H316V166',color,3)
        s+=line('M62 68H322','#caffff',2,1,'class="sweep"')
    if i==1:
        for a in range(4):
            for b in range(4):
                x,y=192+34*(a-b),102+16*(a+b)
                h=[10,26,40,20,16,65,24,8,21,34,47,14,10,18,13,11][4*a+b]
                s+=f'<g transform="translate({x} {y-h})" stroke="{color}" stroke-width=".9"><path d="M-15 0L0 7V{h+7}l-15 -7Z" fill="#704323"/><path d="M15 0L0 7V{h+7}l15 -7Z" fill="#312638"/><path d="M-15 0L0 -7L15 0L0 7Z" fill="#ffcb63"/></g>'
        s+='<g class="hover"><path d="M226 100 Q184 56 226 46 Q268 56 226 100" fill="#fff2bf"/>'+dot(226,65,8,'#5a3716')+'</g>'
    if i==2:
        layers=[[(78+n*76,126+(m-(count-1)/2)*30) for m in range(count)] for n,count in enumerate([3,5,4,2])]
        for left,right in zip(layers,layers[1:]):
            for p in left:
                for q in right:
                    s+=line(path([p,q]),color,1.3,.5)
        for k in range(3):
            s+=line(path(layer[k%len(layer)] for layer in layers),'white',2,1,f'class="pulse" style="animation-duration:5s;animation-delay:-{k*1.7}s"')
        for layer in layers:
            for x,y in layer:
                s+=dot(x,y,10,'#6247a1')+dot(x,y,6,color)+dot(x-2,y-2,2,'white')
    s+=line('M24 225H360',color,1,.45)+label(24,270,name,34,'#f6faff',700)
    for n,t in enumerate(copy):
        s+=label(24,307+27*n,t,22,'#d0dbe8')
    s+=label(24,383,tools,17,color,700)+'</g>'
save('showcase',s+'</svg>')
for name in ['arena','skills','journey','stack','signal','footer',*[p.stem for p in A.glob('sec_*.svg')]]:
    raw=read(name).replace('<g opacity="0">','<g opacity="1">').replace(' opacity="0"><animate attributeName="opacity" from="0"',' opacity="1"><animate attributeName="opacity" from="0"')
    if name.startswith('sec_') and '#0b1220' not in raw:
        raw=raw.replace('</defs>','</defs><rect width="1200" height="76" rx="12" fill="#0b1220"/><g transform="translate(18 0)">').replace('</svg>','</g></svg>')
    save(name,raw)

    if name in ('skills','arena'):
        raw=re.sub(r'(width|stroke-dashoffset)="[\d.]+"([^>]*><animate attributeName="\1" from="[\d.]+" to="([\d.]+)")',r'\1="\3"\2',raw)
    if not name.startswith('sec_') and 'id="base"' not in raw:
        raw=raw.replace('</defs>','</defs><rect id="base" width="100%" height="100%" rx="16" fill="#080e18"/>',1)
    save(name,raw)
save('horizon',hero.replace('opacity="0"><tspan','opacity="1"><tspan',1))
