"""Generate GitHub contribution and language SVGs for Apoorv's public profile.

Requires GITHUB_TOKEN; failed API requests leave the last valid cards untouched.
Language percentages are GitHub Linguist bytes, not source lines or skill ratings.
"""
import calendar
import datetime as dt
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


def api(path, token, payload=None, with_headers=False):
    request = urllib.request.Request('https://api.github.com' + path,
        data=json.dumps(payload).encode() if payload else None,
        headers={'Authorization': 'Bearer ' + token,
                 'Accept': 'application/vnd.github+json',
                 'Content-Type': 'application/json',
                 'User-Agent': 'apoorv-profile-analytics'})
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
        headers = response.headers
    if isinstance(result, dict) and result.get('errors'):
        raise RuntimeError(str(result['errors']))
    return (result, headers) if with_headers else result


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
    authored_commits = 0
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
            if repo.get('default_branch'):
                try:
                    commits, headers = api(
                        f"/repos/{USER}/{repo['name']}/commits?author={USER}&per_page=1",
                        token, with_headers=True)
                except urllib.error.HTTPError as error:
                    if error.code != 409:  # GitHub returns 409 for empty repositories.
                        raise
                    commits, headers = [], {}
                if not isinstance(commits, list):
                    raise RuntimeError('Unexpected commit response')
                last = re.search(r'<[^>]*[?&]page=(\d+)[^>]*>;\s*rel="last"', headers.get('Link', ''))
                authored_commits += int(last.group(1)) if last else len(commits)
        if len(repos) < 100:
            break
        page += 1
        if page > 50:
            raise RuntimeError('Repository pagination limit exceeded')
    return data, days, languages, authored_commits


def wrap(width, height, content, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title, quote=True)}">'
            f'<rect width="{width}" height="{height}" rx="16" fill="#07090c"/>'
            f'<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="15.5" '
            f'fill="none" stroke="#3b3d43"/>{content}</svg>')


def heading(width, name, period):
    return (f'<text x="28" y="39" fill="#faf7f4" font-family="Arial,sans-serif" '
            f'font-size="18" font-weight="700">{name}</text>'
            f'<text x="{width-28}" y="39" text-anchor="end" fill="#aeb0b5" '
            f'font-family="Arial,sans-serif" font-size="12">{period}</text>')


def activity(data, days, commits, compact):
    width, height = (440, 224) if compact else (880, 270)
    total = data['totalContributions']
    active = sum(day['contributionCount'] > 0 for day in days)
    monthly = {}
    for day in days:
        month = day['date'][:7]
        monthly[month] = monthly.get(month, 0) + day['contributionCount']
    months = list(monthly.items())[-12:]
    content = heading(width, 'Contribution activity', 'Past year' if compact else f"{days[0]['date']} to {days[-1]['date']}")
    positions = (28, 176, 315) if compact else (28, 320, 610)
    labels = ('contributions', 'active days', 'branch commits') if compact else (
        'profile contributions', 'active days', 'authored default-branch commits')
    for x, number, label, color in zip(positions, (total, active, commits), labels,
                                        ('#ff906f', '#faf7f4', '#faf7f4')):
        content += (f'<text x="{x}" y="91" fill="{color}" font-family="Arial,sans-serif" '
                    f'font-size="{28 if compact else 38}" font-weight="700">{number:,}</text>'
                    f'<text x="{x}" y="115" fill="#b6b8bd" font-family="Arial,sans-serif" '
                    f'font-size="12">{label}</text>')
    chart_width, chart_height = width - 56, 70 if compact else 94
    gap = 5 if compact else 10
    bar_width = (chart_width - gap * (len(months)-1)) / max(1, len(months))
    high = max((value for _, value in months), default=1) or 1
    for i, (month, value) in enumerate(months):
        x = 28 + i * (bar_width + gap)
        bar_height = max(2, value / high * chart_height)
        content += (f'<rect x="{x:.1f}" y="{141+chart_height-bar_height:.1f}" '
                    f'width="{bar_width:.1f}" height="{bar_height:.1f}" rx="3" fill="#ff906f" '
                    f'opacity="{.5+.5*value/high:.2f}"/>')
        if not compact or i % 2 == 0:
            label = calendar.month_abbr[int(month[5:7])]
            content += (f'<text x="{x+bar_width/2:.1f}" y="{157+chart_height}" '
                        f'text-anchor="middle" fill="#aeb0b5" font-family="Arial,sans-serif" '
                        f'font-size="10">{label}</text>')
    alt = (f'{total:,} profile contributions and {active} active days in the past year; '
           f'{commits:,} authored default-branch commits in owned public repositories. Monthly activity chart.')
    return wrap(width, height, content, alt), alt


def language_card(languages, compact):
    width, height = (440, 224) if compact else (880, 270)
    total = sum(languages.values())
    content = heading(width, 'Repository languages', 'GitHub-reported bytes')
    if not total:
        content += '<text x="28" y="105" fill="#b6b8bd" font-family="Arial,sans-serif">No language data available.</text>'
        alt = 'No language data in owned public repositories.'
    else:
        ranked = sorted(languages.items(), key=lambda item: item[1], reverse=True)
        shown = ranked[:4 if compact else 6]
        remainder = sum(size for _, size in ranked[len(shown):])
        if remainder:
            shown.append(('Other', remainder))
        colors = ['#ff906f', '#e5ad78', '#a8a4b8', '#84aaa7', '#b98283', '#d1c4ae', '#777a84']
        pos = 28.0
        columns = 2 if compact else 3
        for i, (name, size) in enumerate(shown):
            length = (width - 56) * size / total
            content += f'<rect x="{pos:.2f}" y="66" width="{length:.2f}" height="18" fill="{colors[i]}"/>'
            pos += length
            x = 28 + (i % columns) * (width - 56) / columns
            y = 119 + (i // columns) * (30 if compact else 37)
            content += (f'<rect x="{x}" y="{y-10}" width="9" height="9" rx="2" fill="{colors[i]}"/>'
                        f'<text x="{x+16}" y="{y}" fill="#e8e8ea" font-family="Arial,sans-serif" '
                        f'font-size="12">{html.escape(name)} {size/total:.1%}</text>')
        alt = 'GitHub-reported language bytes: ' + ', '.join(f'{name} {size/total:.1%}' for name, size in shown)
    content += (f'<text x="28" y="{height-17}" fill="#aeb0b5" font-family="Arial,sans-serif" '
                'font-size="11">Owned, non-fork public repos · GitHub Linguist data · not a skill rating</text>')
    return wrap(width, height, content, alt), alt


def main():
    token = os.environ.get('GITHUB_TOKEN')
    if not token:
        raise RuntimeError('GITHUB_TOKEN required; published cards unchanged')
    data, days, languages, commits = collect(token)  # No writes before every API call succeeds.
    source = (ROOT / 'README.md').read_text()
    if source.count(START) != 1 or source.count(END) != 1:
        raise RuntimeError('README analytics markers missing or duplicated')
    cards = {}
    for name, result in (('activity', activity(data, days, commits, False)),
                         ('activity-compact', activity(data, days, commits, True)),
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

<p align="center"><sub>Contributions cover the past year. Commit count includes authored commits on default branches of owned, non-fork public repositories. Language percentages use GitHub-reported bytes; they do not measure proficiency.</sub></p>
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
