"""Rebuild stable, repository-hosted README artwork without external packages."""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/readme'
OUT.mkdir(parents=True, exist_ok=True)


def svg(name, width, height, body, label):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label, quote=True)}">'
        + body + '</svg>\n', encoding='utf-8')


# The live SVG is its own animation source. A separate static file is GitHub's
# reduced-motion fallback; CSS media queries inside an SVG are not universally
# applied when that SVG is embedded as an image.
header = (OUT / 'header.svg').read_text()
static = re.sub(r'<style>.*?</style>',
    '<style>text{font-family:Arial,sans-serif}.mono{font-family:monospace}'
    '.phrase{opacity:0}.p1{opacity:1}</style>', header, flags=re.S)
(OUT / 'header-static.svg').write_text(static)


def badge(name, label, mark, width=132):
    body = (f'<rect x=".5" y=".5" width="{width-1}" height="31" rx="8" fill="#17191d" stroke="#4b4c51"/>'
            '<rect x="1" y="1" width="31" height="30" rx="7" fill="#342521"/>'
            f'<text x="16" y="21" text-anchor="middle" fill="#fb8065" '
            f'font-family="Arial,sans-serif" font-weight="700" font-size="12">{escape(mark)}</text>'
            f'<text x="42" y="21" fill="#f3f0ed" font-family="Arial,sans-serif" '
            f'font-size="12" font-weight="600">{escape(label)}</text>')
    svg(name, width, 32, body, label)


for filename, label, mark, width in [
    ('stack-cpp.svg', 'C++', 'C++', 106),
    ('stack-python.svg', 'Python', 'Py', 118),
    ('stack-javascript.svg', 'JavaScript', 'JS', 140),
    ('stack-react.svg', 'React', 'R', 108),
    ('stack-vite.svg', 'Vite', 'V', 101),
    ('stack-tailwind.svg', 'Tailwind', 'Tw', 125),
    ('stack-node.svg', 'Node.js', 'N', 120),
    ('stack-express.svg', 'Express', 'Ex', 120),
    ('stack-fastapi.svg', 'FastAPI', 'F', 120),
    ('stack-postgresql.svg', 'PostgreSQL', 'Pg', 144),
    ('stack-tensorflow.svg', 'TensorFlow', 'TF', 145),
    ('stack-scikit.svg', 'Scikit-learn', 'Sk', 145),
    ('link-github.svg', 'GitHub', 'GH', 118),
    ('link-linkedin.svg', 'LinkedIn', 'in', 124),
    ('link-email.svg', 'Email', '@', 110),
    ('link-leetcode.svg', 'LeetCode', 'LC', 128),
    ('link-codechef.svg', 'CodeChef', 'CC', 128),
]:
    badge(filename, label, mark, width)


def card(filename, eyebrow, title, detail, tech, picture):
    body = ('<rect x=".5" y=".5" width="879" height="211" rx="15" fill="#111317" stroke="#44454b"/>'
            '<path d="M26 55H854" stroke="#37393e"/>'
            f'<text x="27" y="33" fill="#fb8065" font-family="Arial,sans-serif" '
            f'font-size="11" font-weight="700" letter-spacing="2">{escape(eyebrow)}</text>'
            f'<text x="27" y="91" fill="#faf7f4" font-family="Arial,sans-serif" '
            f'font-size="27" font-weight="700">{escape(title)}</text>'
            f'<text x="27" y="119" fill="#c6c5c8" font-family="Arial,sans-serif" '
            f'font-size="14">{escape(detail)}</text>'
            f'<text x="27" y="180" fill="#f4ad99" font-family="Arial,sans-serif" '
            f'font-size="12">{escape(tech)}</text>'
            f'<path d="M704 109H790l35 28-35 28h-86l-35-28z" fill="none" stroke="#fb8065" opacity=".75"/>'
            f'<text x="747" y="142" text-anchor="middle" fill="#fb8065" '
            f'font-family="Arial,sans-serif" font-weight="700" font-size="14">{escape(picture)}</text>')
    svg(filename, 880, 212, body, title + '. ' + detail)


card('project-bharatinvest.svg', '01 / DATA + PRODUCT', 'BharatInvest AI',
     'An Indian equity research dashboard with charts and AI-assisted insights.',
     'React  /  Node + Express  /  PostgreSQL  /  FastAPI', 'BI')
card('project-meshrescue.svg', '02 / SIMULATION + EDGE AI', 'MeshRescue',
     'A disaster-response simulation for messaging and hazard-aware routing.',
     'React  /  TensorFlow.js  /  YAMNet', 'MR')

footer = ('<rect x=".5" y=".5" width="879" height="79" rx="13" fill="#111317" stroke="#44454b"/>'
          '<path d="M25 16V64" stroke="#fb8065" stroke-width="3"/>'
          '<text x="42" y="36" fill="#faf7f4" font-family="Arial,sans-serif" '
          'font-size="16" font-weight="700">Make it useful. Make it work.</text>'
          '<text x="42" y="56" fill="#b6b8bd" font-family="Arial,sans-serif" '
          'font-size="12">Apoorv Verma  ·  Building across product, data, and AI</text>')
svg('footer.svg', 880, 80, footer, 'Make it useful. Make it work. Apoorv Verma.')
