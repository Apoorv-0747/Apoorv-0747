"""Generate compact contribution and language cards for Apoorv's profile."""
import calendar
import hashlib
import html
import json
import os
from pathlib import Path
import re
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets/readme'
START, END = '<!-- analytics:start -->', '<!-- analytics:end -->'
USER = 'Apoorv-0747'
VIOLET = '#a78bfa'
MINT = '#66cdb8'


def api(path, token, payload=None):
    request = urllib.request.Request('https://api.github.com' + path,
        data=json.dumps(payload).encode() if payload else None,
        headers={'Authorization': 'Bearer ' + token,
                 'Accept': 'application/vnd.github+json',
                 'Content-Type': 'application/json',
                 'User-Agent': 'apoorv-profile-analytics'})
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if isinstance(result, dict) and result.get('errors'):
        raise RuntimeError(str(result['errors']))
    return result


def collect(token):
    query = '''query($login:String!){user(login:$login){contributionsCollection{
      contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}
    }}}'''
    response = api('/graphql', token, {'query': query, 'variables': {'login': USER}})
    data = response['data']['user']['contributionsCollection']['contributionCalendar']
    days = [day for week in data['weeks'] for day in week['contributionDays']]
    if not days:
        raise RuntimeError('Empty contribution calendar')
    languages = {}
    page = 1
    while True:
        repos = api(f'/users/{USER}/repos?type=owner&per_page=100&page={page}', token)
        if not isinstance(repos, list):
            raise RuntimeError('Unexpected repository response')
        for repo in repos:
            if repo['fork'] or repo['private']:
                continue
            counts = api(f"/repos/{USER}/{repo['name']}/languages", token)
            for name, size in counts.items():
                languages[name] = languages.get(name, 0) + size
        if len(repos) < 100:
            break
        page += 1
        if page > 50:
            raise RuntimeError('Repository pagination limit exceeded')
    return data, days, languages


def wrap(width, height, content, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title, quote=True)}">'
            f'<rect width="{width}" height="{height}" rx="16" fill="#080a0e"/>'
            f'<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="15.5" '
            f'fill="none" stroke="#3b3d43"/>{content}</svg>')


def activity(data, days, compact):
    width, height = (440, 262) if compact else (880, 250)
    total = data['totalContributions']
    active = sum(day['contributionCount'] > 0 for day in days)
    monthly = {}
    for day in days:
        month = day['date'][:7]
        monthly[month] = monthly.get(month, 0) + day['contributionCount']
    months = list(monthly.items())[-12:]
    chart_left, chart_right = (26, 414) if compact else (324, 850)
    chart_top, chart_bottom = (153, 224) if compact else (66, 210)
    high = max((value for _, value in months), default=1) or 1
    points = [(chart_left + i * (chart_right-chart_left)/max(1, len(months)-1),
               chart_bottom - value/high*(chart_bottom-chart_top-10))
              for i, (_, value) in enumerate(months)]
    peak = max(range(len(months)), key=lambda i: months[i][1]) if months else 0
    content = (f'<defs><linearGradient id="activity-fill" x1="0" y1="0" x2="0" y2="1">'
               f'<stop stop-color="{MINT}" stop-opacity=".28"/>'
               f'<stop offset="1" stop-color="{MINT}" stop-opacity="0"/></linearGradient></defs>')
    if compact:
        content += (f'<text x="26" y="35" fill="{VIOLET}" font-family="Arial,sans-serif" font-size="10" '
                    f'font-weight="700" letter-spacing="1.4">APOORV / ACTIVITY</text>'
                    '<text x="26" y="63" fill="#f5f4f7" font-family="Arial,sans-serif" font-size="22" font-weight="700">Apoorv Verma</text>'
                    '<text x="26" y="81" fill="#aeb0b8" font-family="Arial,sans-serif" font-size="11">@Apoorv-0747 · past year</text>')
        for x, number, label, tint in [(26, total, 'Contributions', VIOLET), (219, active, 'Active days', MINT)]:
            content += (f'<text x="{x}" y="121" fill="{tint}" font-family="Arial,sans-serif" font-size="28" font-weight="700">{number:,}</text>'
                        f'<text x="{x}" y="137" fill="#b7b9c1" font-family="Arial,sans-serif" font-size="10">{label}</text>')
    else:
        content += (f'<text x="28" y="35" fill="{VIOLET}" font-family="Arial,sans-serif" font-size="10" '
                    f'font-weight="700" letter-spacing="1.6">APOORV / ACTIVITY</text>'
                    '<text x="28" y="72" fill="#f5f4f7" font-family="Arial,sans-serif" font-size="27" font-weight="700">Apoorv Verma</text>'
                    '<text x="28" y="93" fill="#aeb0b8" font-family="Arial,sans-serif" font-size="12">@Apoorv-0747 · past year</text>'
                    f'<text x="28" y="151" fill="{VIOLET}" font-family="Arial,sans-serif" font-size="38" font-weight="700">{total:,}</text>'
                    '<text x="28" y="169" fill="#b7b9c1" font-family="Arial,sans-serif" font-size="11">Contributions</text>'
                    f'<text x="169" y="151" fill="{MINT}" font-family="Arial,sans-serif" font-size="38" font-weight="700">{active}</text>'
                    '<text x="169" y="169" fill="#b7b9c1" font-family="Arial,sans-serif" font-size="11">Active days</text>'
                    '<path d="M298 28v194" stroke="#30343d" stroke-width="1"/>'
                    '<text x="324" y="39" fill="#aeb0b8" font-family="Arial,sans-serif" font-size="11">MONTHLY CONTRIBUTIONS</text>')
    for fraction in (0, .5, 1):
        y = chart_top + fraction * (chart_bottom-chart_top)
        content += f'<path d="M{chart_left} {y:.1f}H{chart_right}" stroke="#333843" stroke-dasharray="3 6" opacity=".7"/>'
    if points:
        path = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in points)
        area = path + f' L{chart_right},{chart_bottom} L{chart_left},{chart_bottom} Z'
        content += (f'<path d="{area}" fill="url(#activity-fill)"/>'
                    f'<path d="{path}" fill="none" stroke="{MINT}" stroke-width="3" '
                    'stroke-linecap="round" stroke-linejoin="round"/>')
        for i, (x,y) in enumerate(points):
            if not compact or i in (0, peak, len(points)-1):
                color = VIOLET if i == peak else MINT
                content += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4 if i == peak else 2.6}" fill="{color}"/>'
        for i in (0, len(months)//2, len(months)-1):
            x = points[i][0]
            anchor = 'start' if i == 0 else ('end' if i == len(months)-1 else 'middle')
            label = calendar.month_abbr[int(months[i][0][5:7])] + ' ’' + months[i][0][2:4]
            content += f'<text x="{x:.1f}" y="{chart_bottom+20}" text-anchor="{anchor}" fill="#aeb0b8" font-family="Arial,sans-serif" font-size="10">{label}</text>'
    alt = f'Apoorv Verma: {total:,} contributions and {active} active days in the past year; monthly line chart.'
    return wrap(width, height, content, alt), alt


def language_card(languages, compact):
    width, height = (440, 184) if compact else (880, 156)
    total = sum(languages.values())
    content = (f'<text x="26" y="37" fill="#f5f4f7" font-family="Arial,sans-serif" font-size="17" font-weight="700">Public code</text>'
               f'<text x="{width-26}" y="37" text-anchor="end" fill="#aeb0b8" font-family="Arial,sans-serif" font-size="11">Languages</text>')
    if not total:
        content += '<text x="28" y="105" fill="#b6b8bd" font-family="Arial,sans-serif">No language data available.</text>'
        alt = 'No language data in owned public repositories.'
    else:
        ranked = sorted(languages.items(), key=lambda item: item[1], reverse=True)
        shown = ranked[:4 if compact else 5]
        remainder = sum(size for _, size in ranked[len(shown):])
        if remainder:
            shown.append(('Other', remainder))
        colors = [VIOLET, MINT, '#9cb7df', '#c5a9d9', '#93a4b9', '#c5ba9e']
        pos = 26.0
        columns = 2 if compact else 3
        for i, (name, size) in enumerate(shown):
            length = (width - 52) * size / total
            content += f'<rect x="{pos:.2f}" y="61" width="{length:.2f}" height="12" fill="{colors[i]}"/>'
            pos += length
            x = 26 + (i % columns) * (width - 52) / columns
            y = 104 + (i // columns) * (27 if compact else 30)
            content += (f'<circle cx="{x+4}" cy="{y-4}" r="4" fill="{colors[i]}"/>'
                        f'<text x="{x+16}" y="{y}" fill="#e8e8ea" font-family="Arial,sans-serif" font-size="12">{html.escape(name)}</text>'
                        f'<text x="{x+(width-52)/columns-16:.1f}" y="{y}" text-anchor="end" fill="#f5f4f7" '
                        f'font-family="Arial,sans-serif" font-size="12" font-weight="700">{size/total:.1%}</text>')
        alt = 'GitHub-reported language bytes: ' + ', '.join(f'{name} {size/total:.1%}' for name, size in shown)
    return wrap(width, height, content, alt), alt


def main():
    token = os.environ.get('GITHUB_TOKEN')
    if not token:
        raise RuntimeError('GITHUB_TOKEN required; published cards unchanged')
    data, days, languages = collect(token)  # No writes before every API call succeeds.
    source = (ROOT / 'README.md').read_text()
    if source.count(START) != 1 or source.count(END) != 1:
        raise RuntimeError('README analytics markers missing or duplicated')
    cards = {}
    for name, result in (('activity', activity(data, days, False)),
                         ('activity-compact', activity(data, days, True)),
                         ('languages', language_card(languages, False)),
                         ('languages-compact', language_card(languages, True))):
        content, alt = result
        digest = hashlib.sha256(content.encode()).hexdigest()[:12]
        cards[name] = (f'{name}-{digest}.svg', content, alt)
    a, ac, l, lc = (cards[name] for name in ('activity', 'activity-compact', 'languages', 'languages-compact'))
    body = f'''{START}
### GitHub analytics

<p align="center"><a href="https://github.com/{USER}"><picture>
  <source media="(max-width: 600px)" srcset="assets/readme/{ac[0]}" />
  <img src="assets/readme/{a[0]}" width="880" alt="{html.escape(a[2], quote=True)}" />
</picture></a></p>

<p align="center"><a href="https://github.com/{USER}?tab=repositories"><picture>
  <source media="(max-width: 600px)" srcset="assets/readme/{lc[0]}" />
  <img src="assets/readme/{l[0]}" width="880" alt="{html.escape(l[2], quote=True)}" />
</picture></a></p>

{END}'''
    updated = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda _: body, source, flags=re.S)
    ASSETS.mkdir(exist_ok=True, parents=True)
    for filename, content, _ in cards.values():
        (ASSETS / filename).write_text(content)
    if updated != source:
        (ROOT / 'README.md').write_text(updated)
    new_names = {item[0] for item in cards.values()}
    for prefix in ('activity-', 'languages-'):
        for old in ASSETS.glob(prefix + '*.svg'):
            if old.name not in new_names:
                old.unlink()


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        sys.exit(f'Analytics unchanged: {error}')
