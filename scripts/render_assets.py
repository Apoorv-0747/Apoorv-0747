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
  <linearGradient id="surface" x1="0" y1="0" x2=".7" y2="1"><stop stop-color="#101216"/><stop offset=".56" stop-color="#090b0e"/><stop offset="1" stop-color="#050608"/></linearGradient>
  <radialGradient id="warm"><stop stop-color="#ff906f" stop-opacity=".11"/><stop offset="1" stop-color="#ff906f" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="23" height="23" patternUnits="userSpaceOnUse"><path d="M23 0H0V23" fill="none" stroke="#7e858e" stroke-width=".55" opacity=".15"/></pattern>
  <clipPath id="frame"><rect x="1" y="1" width="878" height="238" rx="18"/></clipPath>
</defs>
<style>
  .cursor{animation:breathe 4s ease-in-out infinite}
  @keyframes breathe{50%{opacity:.55}}
  @media(prefers-reduced-motion:reduce){.cursor{animation:none}}
</style>
<g clip-path="url(#frame)">
  <rect width="880" height="240" fill="url(#surface)"/>
  <rect width="880" height="240" fill="url(#grid)"/>
  <ellipse cx="755" cy="139" rx="220" ry="135" fill="url(#warm)"/>
  <path d="M0 42h880" stroke="#34383e" stroke-width="1.2"/>
  <path d="M38 71h804v143H38z" fill="#06080a" fill-opacity=".20" stroke="#3c4148" stroke-width="1.1"/>
  <path d="M46 71h44M790 71h44M46 214h44M790 214h44" stroke="#777d84" stroke-opacity=".35"/>
  <path d="M31 99h15m-15 29h15m-15 29h15m-15 29h15M834 99h15m-15 29h15m-15 29h15m-15 29h15" stroke="#646a71" stroke-width="1" opacity=".6"/>
  <path d="M62 193h756" stroke="#43484e" stroke-width="1" opacity=".8"/>
</g>
<rect x="1" y="1" width="878" height="238" rx="18" fill="none" stroke="#474a51" stroke-width="1.5"/>
<circle cx="24" cy="21" r="3.7" fill="#ff906f"/><circle cx="42" cy="21" r="3.7" fill="#dbad72"/><circle cx="60" cy="21" r="3.7" fill="#7eb39a"/>
<text x="84" y="25" fill="#a9abb1" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="11">apoorv@dev ~ / profile</text>
<text x="850" y="25" text-anchor="end" fill="#a9abb1" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="10">BUILD / LEARN / SHIP</text>
<text x="66" y="121" fill="#f7f5f3" font-family="Arial,sans-serif" font-size="43" font-weight="750" letter-spacing="-1.3">Apoorv Verma</text>
<text x="67" y="151" fill="#c6c8cc" font-family="Arial,sans-serif" font-size="16">Full-Stack &amp; Applied AI Developer</text>
<text x="67" y="179" fill="#ff906f" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="13">$</text>
<text x="83" y="179" fill="#bfc1c5" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="12.5">building ideas into working products</text>
<rect class="cursor" x="290" y="168" width="6" height="14" rx="1" fill="#ff906f"/>
<g fill="none" stroke="#616b75" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" opacity=".82">
  <path d="M629 101v63M629 101h73l20 21h49"/>
  <path d="M653 101v24h42l31 30h51"/>
  <path d="M638 165h62l25-27h50"/>
</g>
<g fill="#ff906f"><circle cx="629" cy="101" r="2.7"/><circle cx="777" cy="155" r="2.8"/><circle cx="771" cy="122" r="2.3"/></g>
</svg>'''
static_header = re.sub(r'<style>.*?</style>', '', header, flags=re.S)
static_header = re.sub(r'<circle class="signal.*?/>', '', static_header)
static_header = re.sub(r'<rect class="cursor".*?/>', '', static_header)
write('header-static.svg', static_header)
banner_base = re.sub(r'<style>.*?</style>', '', header, flags=re.S)
banner_base = re.sub(r'<text x="67" y="179".*?<g fill="none"', '<g fill="none"', banner_base, flags=re.S)
write('header-base.svg', banner_base)


SLUGS = {
    'cpp': 'cplusplus', 'node': 'nodedotjs', 'tailwind': 'tailwindcss',
    'scikit': 'scikitlearn', 'email': 'gmail',
}

# Bright, recognizable brand tones remain legible on the dark badge surface.
BRAND_COLORS = {
    'cpp': '#5C9CDD', 'python': '#FFD343', 'javascript': '#F7DF1E',
    'react': '#61DAFB', 'vite': '#A88BFF', 'tailwind': '#38BDF8',
    'node': '#8CCF58', 'express': '#ECEFF1', 'fastapi': '#35C2AE',
    'postgresql': '#6493C8', 'tensorflow': '#FF8A32',
    'scikit': '#F7A64A', 'github': '#F5F5F5', 'linkedin': '#62ACED',
    'email': '#EA665C', 'leetcode': '#F7B342', 'codechef': '#D9A177',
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
    color = BRAND_COLORS[kind]
    if kind == 'vite':
        icon = (f'<svg x="7" y="6" width="20" height="20" viewBox="{viewbox}">'
                '<defs><linearGradient id="vite-color" x2="1" y2="1"><stop stop-color="#9B85FF"/>'
                '<stop offset="1" stop-color="#FFD66D"/></linearGradient></defs>'
                f'<path fill="url(#vite-color)" d="{escape(path, quote=True)}"/></svg>')
    elif kind == 'python':
        icon = (f'<svg x="7" y="6" width="20" height="20" viewBox="{viewbox}">'
                '<defs><linearGradient id="python-color" x2="0" y2="1">'
                '<stop stop-color="#69B0DF"/><stop offset=".49" stop-color="#69B0DF"/>'
                '<stop offset=".51" stop-color="#FFD343"/><stop offset="1" stop-color="#FFD343"/>'
                '</linearGradient></defs>'
                f'<path fill="url(#python-color)" d="{escape(path, quote=True)}"/></svg>')
    elif kind == 'email':
        icon = ('''<svg x="7" y="6" width="20" height="20" viewBox="0 0 24 24" fill="none"
                  stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M3 18V6" stroke="#4285F4"/><path d="M3 6l9 7 9-7" stroke="#EA4335"/>
                  <path d="M21 6v12" stroke="#34A853"/><path d="M21 6v5" stroke="#FBBC04"/>
                  </svg>''')
    else:
        icon = (f'<svg x="7" y="6" width="20" height="20" viewBox="{viewbox}" '
                f'fill="{color}"><path d="{escape(path, quote=True)}"/></svg>')
    content = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width*2}" height="64" '
               f'viewBox="0 0 {width} 32" role="img" aria-label="{escape(label, quote=True)}">'
               f'<rect x=".5" y=".5" width="{width-1}" height="31" rx="7" fill="{INK}" stroke="#3b3d43"/>'
               f'<rect x="4.5" y="4.5" width="25" height="23" rx="5" fill="{color}" fill-opacity=".11"/>'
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


trail = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="264" viewBox="0 0 880 132" role="img" aria-label="An animated path linking ideas, building, iteration, and shipping">
<defs>
  <linearGradient id="trace"><stop stop-color="#75514a"/><stop offset=".52" stop-color="{CORAL}"/><stop offset="1" stop-color="#d2a78f"/></linearGradient>
  <linearGradient id="glow"><stop stop-color="{CORAL}" stop-opacity=".16"/><stop offset="1" stop-color="{CORAL}" stop-opacity="0"/></linearGradient>
  <pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".65" fill="#9298a8" opacity=".25"/></pattern>
  <path id="journey" d="M57 79H188L218 54H347L380 79H507L548 48H687L720 79H820"/>
  <path id="motion" d="M0 0H131L161 -25H290L323 0H450L491 -31H630L663 0H763"/>
</defs>
<rect x=".75" y=".75" width="878.5" height="130.5" rx="15" fill="{INK}" stroke="#3b3d43" stroke-width="1.5"/>
<rect x="16" y="16" width="848" height="100" fill="url(#dots)"/>
<ellipse cx="545" cy="64" rx="230" ry="72" fill="url(#glow)"/>
<text x="28" y="29" fill="{PAPER}" font-family="Arial,sans-serif" font-size="14" font-weight="700">From idea to impact</text>
<path d="M28 38h824" stroke="#353940"/>
<use href="#journey" fill="none" stroke="#31353a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<use href="#journey" fill="none" stroke="url(#trace)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity=".82"/>
<g fill="{CORAL}"><rect x="182" y="73" width="12" height="12" rx="3"/><rect x="374" y="73" width="12" height="12" rx="3"/><rect x="542" y="42" width="12" height="12" rx="3"/><rect x="714" y="73" width="12" height="12" rx="3"/></g>
<g fill="{MUTED}" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="10"><text x="45" y="108">01 / IDEA</text><text x="284" y="108">02 / BUILD</text><text x="526" y="108">03 / REFINE</text><text x="755" y="108">04 / SHIP</text></g>
__PULSE__
</svg>'''
pulse = f'''<g transform="translate(57 79)"><circle r="15" fill="{CORAL}" opacity=".12"><animateMotion dur="10s" repeatCount="indefinite"><mpath href="#motion"/></animateMotion></circle>
<circle r="5" fill="{PAPER}" stroke="{CORAL}" stroke-width="3"><animateMotion dur="10s" repeatCount="indefinite"><mpath href="#motion"/></animateMotion></circle></g>'''
write('trail.svg', trail.replace('__PULSE__', pulse))
write('trail-static.svg', trail.replace('__PULSE__', f'<circle cx="548" cy="48" r="6" fill="{PAPER}" stroke="{CORAL}" stroke-width="3"/>'))

write('footer.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="88" viewBox="0 0 880 44" role="img" aria-label="Apoorv Verma — from idea to working system">
<path d="M1 3h878" stroke="#393b42"/><path d="M1 3h112" stroke="{CORAL}" stroke-width="2"/>
<text x="2" y="30" fill="{MUTED}" font-family="Arial,sans-serif" font-size="12">From idea to working system.</text>
<text x="878" y="30" text-anchor="end" fill="{CORAL}" font-family="monospace" font-size="11">Apoorv Verma / 0747</text>
</svg>''')
