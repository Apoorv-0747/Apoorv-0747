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
INK = '#080a0e'
PAPER = '#f5f2ef'
MUTED = '#b8b9be'
ACCENT = '#a78bfa'
MINT = '#66cdb8'


def write(name, content):
    (OUT / name).write_text(content.strip() + '\n', encoding='utf-8')


header = '''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="480" viewBox="0 0 880 240" role="img" aria-label="Apoorv Verma — full-stack and applied AI developer">
<defs>
  <linearGradient id="surface" x1="0" y1="0" x2=".7" y2="1"><stop stop-color="#101216"/><stop offset=".56" stop-color="#090b0e"/><stop offset="1" stop-color="#050608"/></linearGradient>
  <radialGradient id="ambient"><stop stop-color="#a78bfa" stop-opacity=".11"/><stop offset="1" stop-color="#a78bfa" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="23" height="23" patternUnits="userSpaceOnUse"><path d="M23 0H0V23" fill="none" stroke="#7e858e" stroke-width=".55" opacity=".15"/></pattern>
  <clipPath id="frame"><rect x="1" y="1" width="878" height="238" rx="18"/></clipPath>
  <clipPath id="type1"><rect x="83" y="164" width="0" height="20"><animate attributeName="width" values="0;266;266;0;0" keyTimes="0;.25;.69;.88;1" dur="4s" repeatCount="indefinite"/></rect></clipPath>
  <clipPath id="type2"><rect x="83" y="164" width="0" height="20"><animate attributeName="width" values="0;187;187;0;0" keyTimes="0;.25;.69;.88;1" dur="4s" repeatCount="indefinite"/></rect></clipPath>
  <clipPath id="type3"><rect x="83" y="164" width="0" height="20"><animate attributeName="width" values="0;222;222;0;0" keyTimes="0;.25;.69;.88;1" dur="4s" repeatCount="indefinite"/></rect></clipPath>
</defs>
<style>
  .phrase{opacity:0;animation:cycle 12s linear infinite}
  .p2{animation-delay:-8s}.p3{animation-delay:-4s}
  .caret{animation:breathe 1.1s steps(2,end) infinite}
  @keyframes cycle{0%,23%{opacity:1}29%,100%{opacity:0}}
  @keyframes breathe{50%{opacity:.3}}
  @media(prefers-reduced-motion:reduce){.phrase,.caret{animation:none}.p1{opacity:1}.p2,.p3{opacity:0}}
</style>
<g clip-path="url(#frame)">
  <rect width="880" height="240" fill="url(#surface)"/>
  <rect width="880" height="240" fill="url(#grid)"/>
  <ellipse cx="755" cy="139" rx="220" ry="135" fill="url(#ambient)"/>
  <path d="M0 42h880" stroke="#34383e" stroke-width="1.2"/>
  <path d="M38 71h804v143H38z" fill="#06080a" fill-opacity=".20" stroke="#3c4148" stroke-width="1.1"/>
  <path d="M46 71h44M790 71h44M46 214h44M790 214h44" stroke="#777d84" stroke-opacity=".35"/>
  <path d="M31 99h15m-15 29h15m-15 29h15m-15 29h15M834 99h15m-15 29h15m-15 29h15m-15 29h15" stroke="#646a71" stroke-width="1" opacity=".6"/>
  <path d="M62 193h756" stroke="#43484e" stroke-width="1" opacity=".8"/>
</g>
<rect x="1" y="1" width="878" height="238" rx="18" fill="none" stroke="#474a51" stroke-width="1.5"/>
<circle cx="24" cy="21" r="4.3" fill="#ff5f57"/><circle cx="42" cy="21" r="4.3" fill="#febc2e"/><circle cx="60" cy="21" r="4.3" fill="#28c840"/>
<text x="84" y="25" fill="#a9abb1" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="11">apoorv@dev ~ / profile</text>
<text x="850" y="25" text-anchor="end" fill="#a9abb1" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="10">BUILD / LEARN / SHIP</text>
<text x="66" y="121" fill="#f7f5f3" font-family="Arial,sans-serif" font-size="43" font-weight="750" letter-spacing="-1.3">Apoorv Verma</text>
<text x="67" y="151" fill="#c6c8cc" font-family="Arial,sans-serif" font-size="16">Full-Stack &amp; Applied AI Developer</text>
<text x="67" y="179" fill="#66cdb8" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="13">$</text>
<g class="phrase p1"><text x="83" y="179" textLength="266" lengthAdjust="spacingAndGlyphs" clip-path="url(#type1)" fill="#d3d7dc" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="12.5">building ideas into working products</text><rect class="caret" x="83" y="168" width="5" height="14" rx="1" fill="#a78bfa"><animate attributeName="x" values="83;351;351;83;83" keyTimes="0;.25;.69;.88;1" dur="4s" repeatCount="indefinite"/></rect></g>
<g class="phrase p2"><text x="83" y="179" textLength="187" lengthAdjust="spacingAndGlyphs" clip-path="url(#type2)" fill="#d3d7dc" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="12.5">exploring the whole stack</text><rect class="caret" x="83" y="168" width="5" height="14" rx="1" fill="#a78bfa"><animate attributeName="x" values="83;272;272;83;83" keyTimes="0;.25;.69;.88;1" dur="4s" repeatCount="indefinite"/></rect></g>
<g class="phrase p3"><text x="83" y="179" textLength="222" lengthAdjust="spacingAndGlyphs" clip-path="url(#type3)" fill="#d3d7dc" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="12.5">turning ideas into useful tools</text><rect class="caret" x="83" y="168" width="5" height="14" rx="1" fill="#a78bfa"><animate attributeName="x" values="83;307;307;83;83" keyTimes="0;.25;.69;.88;1" dur="4s" repeatCount="indefinite"/></rect></g>
<g fill="none" stroke="#616b75" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" opacity=".82">
  <path d="M629 101v63M629 101h73l20 21h49"/>
  <path d="M653 101v24h42l31 30h51"/>
  <path d="M638 165h62l25-27h50"/>
</g>
<g fill="#66cdb8"><circle cx="629" cy="101" r="2.7"/><circle cx="777" cy="155" r="2.8"/><circle cx="771" cy="122" r="2.3"/></g>
</svg>'''
write('header.svg', header)
static_header = re.sub(r'<style>.*?</style>', '', header, flags=re.S)
static_header = re.sub(r'  <clipPath id="type[123]">.*?</clipPath>\n', '', static_header)
static_header = re.sub(r'<g class="phrase p[123]">.*?</g>\n?', '', static_header)
static_header = static_header.replace('<g fill="none" stroke="#616b75"', '<text x="83" y="179" fill="#d3d7dc" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="12.5">building ideas into working products<tspan fill="#a78bfa"> &#x258C;</tspan></text>\n<g fill="none" stroke="#616b75"')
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
    tint = MINT if kind in ('python', 'react', 'fastapi', 'scikit', 'email', 'leetcode') else ACCENT
    icon = (f'<svg x="7" y="6" width="20" height="20" viewBox="{viewbox}" '
            f'fill="{tint}"><path d="{escape(path, quote=True)}"/></svg>')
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
    tone = MINT if number == '02' else ACCENT
    write(name, f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="192" viewBox="0 0 880 96" role="img" aria-label="{escape(title, quote=True)} — {escape(description, quote=True)}">
<rect x=".5" y=".5" width="879" height="95" rx="12" fill="{INK}" stroke="#3b3d43"/>
<path d="M14 1h90" stroke="{tone}" stroke-width="2"/>
<text x="24" y="31" fill="{tone}" font-family="monospace" font-size="11" letter-spacing="1.3">{number} / PROJECT</text>
<text x="24" y="56" fill="{PAPER}" font-family="Arial,sans-serif" font-size="19" font-weight="700">{escape(title)}</text>
<text x="24" y="76" fill="{MUTED}" font-family="Arial,sans-serif" font-size="12.5">{escape(description)}</text>
<text x="854" y="29" text-anchor="end" fill="#aeb7c9" font-family="monospace" font-size="11">{escape(stack)}</text>
<path d="M828 58h24m-10-10 10 10-10 10" fill="none" stroke="{tone}" stroke-width="1.6"/>
</svg>''')


project('project-bharatinvest.svg', '01', 'BharatInvest AI',
        'Equity research with charts, AI explanations, and PDF reports.',
        'React / FastAPI / PostgreSQL')
project('project-meshrescue.svg', '02', 'MeshRescue',
        'Disaster-response simulation for routing, messaging, and audio triage.',
        'React / TensorFlow.js / WebSockets')


def project_compact(name, number, title, caption):
    tone = MINT if number == '02' else ACCENT
    write(name, f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="164" viewBox="0 0 440 82" role="img" aria-label="{escape(title, quote=True)} — {escape(caption, quote=True)}">
<rect x=".5" y=".5" width="439" height="81" rx="10" fill="{INK}" stroke="#3b3d43"/>
<path d="M12 1h66" stroke="{tone}" stroke-width="2"/>
<text x="18" y="20" fill="{tone}" font-family="monospace" font-size="10">{number} / PROJECT</text>
<text x="18" y="45" fill="{PAPER}" font-family="Arial,sans-serif" font-size="19" font-weight="700">{escape(title)}</text>
<text x="18" y="66" fill="{MUTED}" font-family="Arial,sans-serif" font-size="12">{escape(caption)}</text>
<path d="M404 39h18m-8-8 8 8-8 8" fill="none" stroke="{tone}" stroke-width="1.6"/>
</svg>''')


project_compact('project-bharatinvest-compact.svg', '01', 'BharatInvest AI', 'Market research / AI insights / PDFs')
project_compact('project-meshrescue-compact.svg', '02', 'MeshRescue', 'Routing / messaging / audio triage')

write('link-live.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="180" height="56" viewBox="0 0 90 28" role="img" aria-label="Open live app">
<rect x=".5" y=".5" width="89" height="27" rx="6" fill="{INK}" stroke="#3b3d43"/>
<text x="12" y="18" fill="{ACCENT}" font-family="Arial,sans-serif" font-size="11" font-weight="600">Live app</text>
<path d="M70 16l8-8m-7 0h7v7" fill="none" stroke="{ACCENT}" stroke-width="1.4"/>
</svg>''')


trail = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="284" viewBox="0 0 880 142" role="img" aria-label="Apoorv's animated build trail">
<defs>
  <linearGradient id="route-fill"><stop stop-color="{ACCENT}"/><stop offset="1" stop-color="{MINT}"/></linearGradient>
  <pattern id="small-grid" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="#9298a8" opacity=".22"/></pattern>
  <path id="route" d="M46 103H155L182 74H308L336 100H462L512 59H645L678 88H817"/>
</defs>
<rect x=".5" y=".5" width="879" height="141" rx="15" fill="{INK}" stroke="#3b3d43"/>
<rect x="18" y="38" width="844" height="92" fill="url(#small-grid)"/>
<text x="28" y="30" fill="{PAPER}" font-family="Arial,sans-serif" font-size="15" font-weight="700">Contribution trail</text>
<text x="851" y="29" text-anchor="end" fill="{MUTED}" font-family="monospace" font-size="10">BUILD / LEARN / SHIP</text>
<use href="#route" fill="none" stroke="#39414c" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<use href="#route" fill="none" stroke="url(#route-fill)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>
<g fill="{ACCENT}"><circle cx="155" cy="103" r="3"/><circle cx="336" cy="100" r="3"/><circle cx="512" cy="59" r="3"/><circle cx="678" cy="88" r="3"/></g>
<g fill="#afb4c0" font-family="monospace" font-size="9"><text x="48" y="124">IDEA</text><text x="310" y="124">BUILD</text><text x="575" y="124">ITERATE</text><text x="782" y="124">SHIP</text></g>
__RUNNER__
</svg>'''
runner = '''<g fill="#66cdb8" opacity=".35"><circle r="3"><animateMotion dur="11s" keyPoints="0;0;1" keyTimes="0;.05;1" calcMode="linear" repeatCount="indefinite"><mpath href="#route"/></animateMotion></circle><circle r="4"><animateMotion dur="11s" keyPoints="0;0;1" keyTimes="0;.035;1" calcMode="linear" repeatCount="indefinite"><mpath href="#route"/></animateMotion></circle><circle r="5"><animateMotion dur="11s" keyPoints="0;0;1" keyTimes="0;.02;1" calcMode="linear" repeatCount="indefinite"><mpath href="#route"/></animateMotion></circle></g>
<g><ellipse rx="9" ry="7" fill="#a78bfa"/><circle cx="3" cy="-2.5" r="1.15" fill="#f9f6ff"/><circle cx="3" cy="2.5" r="1.15" fill="#f9f6ff"/><animateMotion dur="11s" rotate="auto" repeatCount="indefinite"><mpath href="#route"/></animateMotion></g>'''
write('trail.svg', trail.replace('__RUNNER__', runner))
write('trail-static.svg', trail.replace('__RUNNER__', '<g fill="#66cdb8" opacity=".55"><circle cx="656" cy="69" r="3"/><circle cx="663" cy="75" r="4"/><circle cx="670" cy="82" r="5"/></g><g transform="translate(678 88) rotate(40)"><ellipse rx="9" ry="7" fill="#a78bfa"/><circle cx="3" cy="-2.5" r="1.15" fill="#f9f6ff"/><circle cx="3" cy="2.5" r="1.15" fill="#f9f6ff"/></g>'))

write('footer.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="88" viewBox="0 0 880 44" role="img" aria-label="Apoorv Verma — from idea to working system">
<path d="M1 3h878" stroke="#393b42"/><path d="M1 3h112" stroke="{ACCENT}" stroke-width="2"/>
<text x="2" y="30" fill="{MUTED}" font-family="Arial,sans-serif" font-size="12">From idea to working system.</text>
<text x="878" y="30" text-anchor="end" fill="{ACCENT}" font-family="monospace" font-size="11">Apoorv Verma / 0747</text>
</svg>''')
