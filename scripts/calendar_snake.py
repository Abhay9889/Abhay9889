"""Render a snake over the public GitHub calendar."""
import re
from urllib.request import urlopen
from datetime import date
from pathlib import Path
with urlopen('https://github.com/users/Abhay9889/contributions',timeout=25) as response:
    page=response.read().decode()
days=sorted((date.fromisoformat(d),int(v)) for d,v in re.findall(r'data-date="([\d-]+)"[^>]*data-level="([0-4])"',page))
if len(days)<350:
    raise ValueError('Incomplete calendar, keeping previous graphic')
colors=['#172437','#144947','#14766d','#22b99e','#71ffe0']
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 230"><title>GitHub contributions</title><rect width="1200" height="230" rx="16" fill="#080e18"/><style>@media(prefers-reduced-motion:reduce){.snake{display:none}}</style>']
points=[]
for d,level in days:
    week,row=divmod((d-days[0][0]).days+(days[0][0].weekday()+1)%7,7)
    x,y=46+21*week,59+21*row
    points.append((week,row if week%2==0 else 6-row,x,y))
    if d.day==1:
        s.append(f'<text x="{x-8}" y="32" fill="#afc2da" font-family="monospace" font-size="16">{d:%b}</text>')
    s.append(f'<rect x="{x-8}" y="{y-8}" width="16" height="16" rx="4" fill="{colors[level]}"/>')
coords=[f'{x} {y}' for _,_,x,y in sorted(points)]
route='M'+' '.join(coords+coords[-2::-1])
s.append('<g class="snake">')
for i in range(9,-1,-1):
    s.append(f'<g opacity="{1-i*.08:.2f}"><animateMotion path="{route}" begin="{-2+i*.092:.3f}s" dur="72s" repeatCount="indefinite" rotate="auto"/><rect x="-8" y="-8" width="16" height="16" rx="5" fill="#fbbf24"/>')
    if not i:
        s.append('<circle cx="3" cy="-4" r="2" fill="#101520"/><circle cx="3" cy="4" r="2" fill="#101520"/>')
    s.append('</g>')
s.append('</g></svg>')
(Path(__file__).resolve().parents[1]/'assets/calendar.svg').write_text(''.join(s),encoding='utf8')
