"""Create the vector artwork used by Apoorv's GitHub profile README.

All images are self-contained SVGs. The banner is drawn at 2x its display size;
text remains visible throughout animation and has a static reduced-motion copy.
"""
from html import escape
from pathlib import Path
import re
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parents[1] / 'assets/readme'
OUT.mkdir(parents=True, exist_ok=True)
INK = '#07090c'
PAPER = '#f5f2ef'
MUTED = '#b8b9be'
CORAL = '#ff906f'


def write(name, content):
    (OUT / name).write_text(content.strip() + '\n', encoding='utf-8')


header = '''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="480" viewBox="0 0 880 240" role="img" aria-label="Apoorv Verma — full-stack and applied AI developer">
<defs>
  <linearGradient id="surface" x2="1" y2="1"><stop stop-color="#080a0d"/><stop offset="1" stop-color="#050608"/></linearGradient>
  <linearGradient id="trace"><stop stop-color="#ff906f" stop-opacity="0"/><stop offset=".5" stop-color="#ff906f"/><stop offset="1" stop-color="#ff906f" stop-opacity="0"/></linearGradient>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="#8d8e92" opacity=".16"/></pattern>
</defs>
<style>
  .signal{animation:move 5s linear infinite}.s2{animation-delay:-2.5s}.live{animation:glow 3s ease-in-out infinite}
  @keyframes move{from{offset-distance:0%}to{offset-distance:100%}}
  @keyframes glow{50%{opacity:.35}}
  @media(prefers-reduced-motion:reduce){.signal,.live{animation:none}.signal{display:none}}
</style>
<rect x="1" y="1" width="878" height="238" rx="18" fill="url(#surface)" stroke="#393b42" stroke-width="1.5"/>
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
<g fill="#080a0d" stroke="#c78570" stroke-width="1.4">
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


SLUGS = {
    'cpp': 'cplusplus', 'node': 'nodedotjs', 'tailwind': 'tailwindcss',
    'scikit': 'scikitlearn', 'email': 'gmail',
}


def brand_path(kind):
    source = OUT / 'icons' / (SLUGS.get(kind, kind) + '.svg')
    root = ET.parse(source).getroot()
    path = root.find('{http://www.w3.org/2000/svg}path')
    if path is None:
        raise ValueError(f'No logo path in {source}')
    return root.attrib['viewBox'], path.attrib['d']


def badge(kind, label, width):
    viewbox, path = brand_path(kind)
    icon = (f'<svg x="7" y="6" width="20" height="20" viewBox="{viewbox}" '
            f'fill="{CORAL}"><path d="{escape(path, quote=True)}"/></svg>')
    content = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width*2}" height="64" '
               f'viewBox="0 0 {width} 32" role="img" aria-label="{escape(label, quote=True)}">'
               f'<rect x=".5" y=".5" width="{width-1}" height="31" rx="7" fill="{INK}" stroke="#3b3d43"/>'
               f'{icon}<text x="40" y="21" fill="{PAPER}" font-family="Arial,sans-serif" '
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


def project(name, number, title, description, stack):
    write(name, f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="192" viewBox="0 0 880 96" role="img" aria-label="{escape(title, quote=True)} — {escape(description, quote=True)}">
<rect x=".5" y=".5" width="879" height="95" rx="12" fill="{INK}" stroke="#3b3d43"/>
<path d="M14 1h90" stroke="{CORAL}" stroke-width="2"/>
<text x="24" y="31" fill="{CORAL}" font-family="monospace" font-size="11" letter-spacing="1.3">{number} / PROJECT</text>
<text x="24" y="56" fill="{PAPER}" font-family="Arial,sans-serif" font-size="19" font-weight="700">{escape(title)}</text>
<text x="24" y="76" fill="{MUTED}" font-family="Arial,sans-serif" font-size="12.5">{escape(description)}</text>
<text x="854" y="29" text-anchor="end" fill="#d6b6a8" font-family="monospace" font-size="11">{escape(stack)}</text>
<path d="M828 58h24m-10-10 10 10-10 10" fill="none" stroke="{CORAL}" stroke-width="1.6"/>
</svg>''')


project('project-bharatinvest.svg', '01', 'BharatInvest AI',
        'Equity research with charts, AI explanations, and PDF reports.',
        'React / FastAPI / PostgreSQL')
project('project-meshrescue.svg', '02', 'MeshRescue',
        'Disaster-response simulation for routing, messaging, and audio triage.',
        'React / TensorFlow.js / WebSockets')


def project_compact(name, number, title, caption):
    write(name, f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="164" viewBox="0 0 440 82" role="img" aria-label="{escape(title, quote=True)} — {escape(caption, quote=True)}">
<rect x=".5" y=".5" width="439" height="81" rx="10" fill="{INK}" stroke="#3b3d43"/>
<path d="M12 1h66" stroke="{CORAL}" stroke-width="2"/>
<text x="18" y="20" fill="{CORAL}" font-family="monospace" font-size="10">{number} / PROJECT</text>
<text x="18" y="45" fill="{PAPER}" font-family="Arial,sans-serif" font-size="19" font-weight="700">{escape(title)}</text>
<text x="18" y="66" fill="{MUTED}" font-family="Arial,sans-serif" font-size="12">{escape(caption)}</text>
<path d="M404 39h18m-8-8 8 8-8 8" fill="none" stroke="{CORAL}" stroke-width="1.6"/>
</svg>''')


project_compact('project-bharatinvest-compact.svg', '01', 'BharatInvest AI', 'Market research / AI insights / PDFs')
project_compact('project-meshrescue-compact.svg', '02', 'MeshRescue', 'Routing / messaging / audio triage')

write('link-live.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="180" height="56" viewBox="0 0 90 28" role="img" aria-label="Open live app">
<rect x=".5" y=".5" width="89" height="27" rx="6" fill="{INK}" stroke="#3b3d43"/>
<text x="12" y="18" fill="{CORAL}" font-family="Arial,sans-serif" font-size="11" font-weight="600">Live app</text>
<path d="M70 16l8-8m-7 0h7v7" fill="none" stroke="{CORAL}" stroke-width="1.4"/>
</svg>''')


write('snake-label.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="72" viewBox="0 0 880 36" role="img" aria-label="Contribution trail">
<path d="M1 35h878" stroke="#393b42"/><circle cx="9" cy="18" r="4" fill="{CORAL}"/>
<text x="24" y="23" fill="{PAPER}" font-family="Arial,sans-serif" font-size="13" font-weight="700" letter-spacing="1.2">CONTRIBUTION TRAIL</text>
<text x="868" y="23" text-anchor="end" fill="{MUTED}" font-family="monospace" font-size="11">APOORV-0747 / LIVE</text>
</svg>''')

write('footer.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="88" viewBox="0 0 880 44" role="img" aria-label="Apoorv Verma — from idea to working system">
<path d="M1 3h878" stroke="#393b42"/><path d="M1 3h112" stroke="{CORAL}" stroke-width="2"/>
<text x="2" y="30" fill="{MUTED}" font-family="Arial,sans-serif" font-size="12">From idea to working system.</text>
<text x="878" y="30" text-anchor="end" fill="{CORAL}" font-family="monospace" font-size="11">Apoorv Verma / 0747</text>
</svg>''')
