"""Create the vector artwork used by Apoorv's GitHub profile README.

All images are self-contained SVGs. The banner is drawn at 2x its display size;
text remains visible throughout animation and has a static reduced-motion copy.
"""
from html import escape
from pathlib import Path
import re

OUT = Path(__file__).resolve().parents[1] / 'assets/readme'
OUT.mkdir(parents=True, exist_ok=True)
INK = '#11151a'
PAPER = '#f5f2ef'
MUTED = '#b8b9be'
CORAL = '#ff906f'


def write(name, content):
    (OUT / name).write_text(content.strip() + '\n', encoding='utf-8')


header = '''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="480" viewBox="0 0 880 240" role="img" aria-label="Apoorv Verma — full-stack and applied AI developer">
<defs>
  <linearGradient id="surface" x2="1" y2="1"><stop stop-color="#171b20"/><stop offset="1" stop-color="#101317"/></linearGradient>
  <linearGradient id="trace"><stop stop-color="#ff906f" stop-opacity="0"/><stop offset=".5" stop-color="#ff906f"/><stop offset="1" stop-color="#ff906f" stop-opacity="0"/></linearGradient>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="#8d8e92" opacity=".16"/></pattern>
</defs>
<style>
  .signal{animation:move 5s linear infinite}.s2{animation-delay:-2.5s}.live{animation:glow 3s ease-in-out infinite}
  @keyframes move{from{offset-distance:0%}to{offset-distance:100%}}
  @keyframes glow{50%{opacity:.35}}
  @media(prefers-reduced-motion:reduce){.signal,.live{animation:none}.signal{display:none}}
</style>
<rect x="1" y="1" width="878" height="238" rx="18" fill="url(#surface)" stroke="#535457" stroke-width="1.5"/>
<path d="M18 1h844M18 239h844" stroke="#ff906f" opacity=".4"/>
<rect x="20" y="20" width="840" height="200" rx="10" fill="url(#dots)"/>
<path d="M42 62h222" stroke="#5b5350"/><circle cx="42" cy="62" r="3" fill="#ff906f"/>
<text x="42" y="49" fill="#ffac92" font-family="Arial,sans-serif" font-size="11" font-weight="700" letter-spacing="2.2">APOORV / 0747</text>
<text x="40" y="116" fill="#f8f6f3" font-family="Arial,sans-serif" font-size="47" font-weight="750" letter-spacing="-1.8">Apoorv Verma</text>
<text x="43" y="147" fill="#d4d3d2" font-family="Arial,sans-serif" font-size="17">Full-stack developer · Applied AI</text>
<path d="M43 165h334" stroke="#505156"/>
<text x="43" y="190" fill="#f0d8ce" font-family="Arial,sans-serif" font-size="15" font-weight="500">From idea to working system.</text>
<text x="43" y="212" fill="#aeb0b4" font-family="Arial,sans-serif" font-size="10" letter-spacing="1.3">OPEN TO INTERNSHIPS &amp; COLLABORATION</text>
<g fill="none" stroke="#6b6260" stroke-width="1.3">
  <path d="M548 118h46l42-43h64"/><path d="M548 118h104l42 42h51"/><path d="M594 118l49 0"/>
  <path d="M700 75l45 0 29 30v42l-29 13"/><path d="M652 118l38 0"/>
</g>
<g fill="#171b20" stroke="#c78570" stroke-width="1.4">
  <circle cx="548" cy="118" r="10"/><circle cx="700" cy="75" r="8"/><circle cx="745" cy="160" r="8"/><circle cx="774" cy="105" r="6"/>
</g>
<g fill="#ff906f"><circle cx="548" cy="118" r="3.5"/><circle cx="700" cy="75" r="2.8"/><circle cx="745" cy="160" r="2.8"/><circle cx="774" cy="105" r="2.5"/></g>
<path id="route1" d="M548 118h46l42-43h64" fill="none"/>
<path id="route2" d="M548 118h104l42 42h51" fill="none"/>
<circle class="signal" r="3.5" fill="#ffd8be" style="offset-path:path('M548 118h46l42-43h64')"/>
<circle class="signal s2" r="3.5" fill="#ffd8be" style="offset-path:path('M548 118h104l42 42h51')"/>
<text x="815" y="205" text-anchor="end" fill="#8f939a" font-family="monospace" font-size="10">BUILD / LEARN / SHIP</text>
</svg>'''
write('header.svg', header)
static_header = re.sub(r'<style>.*?</style>', '', header, flags=re.S)
static_header = re.sub(r'<circle class="signal.*?/>', '', static_header)
write('header-static.svg', static_header)


def mark(kind):
    paths = {
        'cpp': '<path d="M17 7a9 9 0 1 0 0 18"/><path d="M20 12v8m-4-4h8m5-4v8m-4-4h8"/>',
        'python': '<path d="M10 17V8q0-3 3-3h7q3 0 3 3v6h-8q-3 0-3 3"/><path d="M24 15v9q0 3-3 3h-7q-3 0-3-3v-6h8q3 0 3-3"/><circle cx="16" cy="9" r=".8" fill="currentColor"/><circle cx="18" cy="23" r=".8" fill="currentColor"/>',
        'javascript': '<rect x="6" y="5" width="22" height="22" rx="3"/><path d="M16 11v9q0 3-4 2m9-1q4 3 6-1t-3-4q-5-1-2-5 2-2 5 0"/>',
        'react': '<ellipse cx="17" cy="16" rx="12" ry="4.5"/><ellipse cx="17" cy="16" rx="12" ry="4.5" transform="rotate(60 17 16)"/><ellipse cx="17" cy="16" rx="12" ry="4.5" transform="rotate(120 17 16)"/><circle cx="17" cy="16" r="2" fill="currentColor"/>',
        'vite': '<path d="M5 7l12 21L29 7l-8 2-4 10-4-10z"/><path d="M17 6l-3 13 5-2-2 8 6-14-5 2 1-7z"/>',
        'tailwind': '<path d="M6 12q5-8 12-3 4 4 9 0-5 8-12 3-4-4-9 0zm0 9q5-8 12-3 4 4 9 0-5 8-12 3-4-4-9 0z"/>',
        'node': '<path d="M17 3 29 10v13l-12 7L5 23V10z"/><path d="M12 22V11l10 11V11"/>',
        'express': '<path d="M7 10h13m-13 6h10m-10 6h13M21 10l6 12m0-12-6 12"/>',
        'fastapi': '<circle cx="17" cy="16" r="12"/><path d="m19 6-9 12h7l-2 8 9-13h-7z"/>',
        'postgresql': '<ellipse cx="17" cy="8" rx="10" ry="4"/><path d="M7 8v16q10 7 20 0V8M7 16q10 7 20 0"/>',
        'tensorflow': '<path d="M4 11 17 4l13 7-5 3-5-3v16l-5 3V11l-6 3z"/>',
        'scikit': '<circle cx="17" cy="16" r="4"/><circle cx="7" cy="8" r="2"/><circle cx="26" cy="9" r="2"/><circle cx="8" cy="25" r="2"/><circle cx="27" cy="24" r="2"/><path d="m10 10 4 4m6-1 4-3m-4 10 5 3m-12-3-4 4"/>',
        'github': '<path d="M17 3C9 3 4 9 4 16c0 6 4 11 9 13v-5q-4 1-5-3m5 5v-4q-5-1-5-6 0-2 1-4-1-2 0-5 3 0 5 2 3-1 6 0 2-2 5-2 1 3 0 5 1 2 1 4 0 5-5 6v7c5-2 9-7 9-13 0-7-5-13-13-13z"/>',
        'linkedin': '<rect x="5" y="5" width="24" height="24" rx="4"/><circle cx="11" cy="11" r="1.4" fill="currentColor"/><path d="M11 15v9m6 0v-9m0 4q0-5 4-5t4 5v5"/>',
        'email': '<rect x="4" y="7" width="26" height="19" rx="3"/><path d="m5 9 12 9L29 9"/>',
        'leetcode': '<path d="m21 5-12 12 7 7h11M18 11l7 7M14 17h15"/>',
        'codechef': '<path d="M8 17q-3-2-2-5 1-3 5-3 1-5 6-5t6 5q4 0 5 3 1 3-2 5v7H8zM8 18h18m-15 8h12"/>',
    }
    return paths[kind]


def badge(kind, label, width):
    icon = mark(kind)
    content = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width*2}" height="64" '
               f'viewBox="0 0 {width} 32" role="img" aria-label="{escape(label, quote=True)}">'
               f'<rect x=".5" y=".5" width="{width-1}" height="31" rx="7" fill="{INK}" stroke="#55575c"/>'
               f'<g transform="translate(6 4) scale(.73)" fill="none" stroke="{CORAL}" '
               f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{icon}</g>'
               f'<text x="40" y="21" fill="{PAPER}" font-family="Arial,sans-serif" '
               f'font-size="12" font-weight="600">{escape(label)}</text></svg>')
    write(('link-' if kind in ('github','linkedin','email','leetcode','codechef') else 'stack-') + kind + '.svg', content)


for kind, label, width in [
    ('cpp','C++',89), ('python','Python',107), ('javascript','JavaScript',128),
    ('react','React',96), ('vite','Vite',83), ('tailwind','Tailwind CSS',132),
    ('node','Node.js',104), ('express','Express',108), ('fastapi','FastAPI',106),
    ('postgresql','PostgreSQL',129), ('tensorflow','TensorFlow.js',141),
    ('scikit','Scikit-learn',128), ('github','GitHub',104),
    ('linkedin','LinkedIn',110), ('email','Email',94),
    ('leetcode','LeetCode',114), ('codechef','CodeChef',112),
]:
    badge(kind, label, width)


write('snake-label.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="72" viewBox="0 0 880 36" role="img" aria-label="Contribution trail">
<path d="M1 35h878" stroke="#535457"/><circle cx="9" cy="18" r="4" fill="{CORAL}"/>
<text x="24" y="23" fill="{PAPER}" font-family="Arial,sans-serif" font-size="13" font-weight="700" letter-spacing="1.2">CONTRIBUTION TRAIL</text>
<text x="868" y="23" text-anchor="end" fill="{MUTED}" font-family="monospace" font-size="11">APOORV-0747 / LIVE</text>
</svg>''')

write('footer.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="88" viewBox="0 0 880 44" role="img" aria-label="Apoorv Verma — from idea to working system">
<path d="M1 3h878" stroke="#535457"/><path d="M1 3h112" stroke="{CORAL}" stroke-width="2"/>
<text x="2" y="30" fill="{MUTED}" font-family="Arial,sans-serif" font-size="12">From idea to working system.</text>
<text x="878" y="30" text-anchor="end" fill="{CORAL}" font-family="monospace" font-size="11">Apoorv Verma / 0747</text>
</svg>''')
