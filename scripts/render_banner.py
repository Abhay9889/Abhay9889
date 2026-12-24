from pathlib import Path
from random import Random
r=Random(9889)
out=[]
emit=out.append
emit("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 440">
<title>Abhay Singh Yadav — Android, Spring Boot and Edge ML</title>
<defs>
<style>
text{font-family:Arial,sans-serif;fill:#f6f8ff}
.float{animation:lift 6s ease-in-out infinite}
.top{animation:lift 6s ease-in-out infinite -3s}
.flow{stroke-dasharray:32 650;animation:route 5s linear infinite}
@keyframes lift{50%{transform:translateY(-14px)}}
@keyframes route{to{stroke-dashoffset:-682}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<clipPath id="frame"><rect width="1200" height="440" rx="28"/></clipPath>
<radialGradient id="sky" cx="78%" cy="48%" r="65%">
<stop stop-color="#4735ae"/><stop offset=".45" stop-color="#171944"/><stop offset="1" stop-color="#060b20"/>
</radialGradient>
<filter id="blur" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="9"/></filter>""")
for name,colors in [('rim','67fafa 334afa 191456 abaaff 6226ff 210b74 c3eaff'),('glass','6354ff 191e60 090e36 3654a9'),('core','ffffff 76ffff 388aff 955cff')]:
    emit(f'<linearGradient id="{name}" y2="{int(name!="rim")}">')
    for i,c in enumerate(colors.split()):
        emit(f'<stop offset="{i/colors.count(" "):.3f}" stop-color="#{c}"/>')
    emit('</linearGradient>')
emit('</defs><g clip-path="url(#frame)"><rect width="1200" height="440" fill="url(#sky)"/>')
for i in range(145):
    emit(f'<circle cx="{r.randrange(570,1200)}" cy="{r.randrange(440)}" r="{r.choice([.6,1,1.4])}" fill="#bbeaff" opacity="{r.random():.2f}"/>')
for side in [-1,1]:
    for i in range(-6,7):
        d=f'M930 {275+i*16} l{side*230} {side*115} h{side*56} l{side*(120 if side>0 else 8)} {60 if side>0 else 4}'
        emit(f'<path d="{d}" fill="none" stroke="#878aff" opacity=".28"/>')
        if i%3==0:
            emit(f'<path class="flow" style="animation-delay:{r.uniform(-5,0):.2f}s" d="{d}" fill="none" stroke="#73eeff" stroke-width="2"/>')
emit('<g transform="translate(930 220)"><g class="float">')
for n,y in enumerate([82,20,-53]):
    if n==2:
        emit('<g class="top">')
    emit(f'<g transform="translate(0 {y})"><g transform="matrix(1 .5 -1 .5 0 0)">')
    def plate(size,z,fill,stroke='none',width=1):
        emit(f'<rect x="{-size+z}" y="{-size+z}" width="{size*2}" height="{size*2}" rx="{size*.15}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
    for z in range(17,0,-1):
        plate(102,z,'url(#rim)')
    plate(102,13,'#090c31','#898dff')
    plate(102,10,'#090c31','url(#core)',2)
    plate(102,0,'url(#glass)','#bcdeff',1.6)
    plate(94,0,'none','#828aff')
    for a in range(4):
        emit(f'<g transform="rotate({90*a})">')
        for j in range(-8,9):
            emit(f'<path d="M{j*9} -88 v{r.randint(5,19)}" stroke="#96cdff" opacity=".65" stroke-width="2"/>')
        emit('</g>')
    emit('<g filter="url(#blur)">')
    plate(59,0,'url(#core)')
    emit('</g>')
    plate(60,0,'url(#core)','#fff',2)
    if n==2:
        plate(56,0,'#0c1242','url(#rim)',3)
        emit('<path d="M-36 31 L-9 -32 H7 L-19 31Z M11 -23 L36 31 H18 L3 -3Z M-4 15 H8 L15 31 H-11Z" fill="url(#core)"/>')
    emit('</g></g>')
emit("""</g></g></g>
<g transform="translate(66 0)">
<circle cx="7" cy="76" r="7" fill="#67fafa"/>
<text x="27" y="83" font-size="21" style="fill:#afffff">Open to opportunities</text>
<text y="195" x="-5" font-size="100" font-weight="700" letter-spacing="-5">Abhay</text>
<text y="290" x="-5" font-size="100" font-weight="700" letter-spacing="-5">Singh Yadav</text>
<text y="370" font-size="29" style="fill:#c3ceff">Android  /  Spring Boot  /  Edge ML</text>
</g></g></svg>""")
(Path(__file__).resolve().parents[1]/'assets/silicon.svg').write_text('\n'.join(out),encoding='utf8')


