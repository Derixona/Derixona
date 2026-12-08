#!/usr/bin/env python3
"""Refresh local GitHub stats/activity SVGs using public data, not third-party cards.

Uses Python's standard library. GITHUB_TOKEN is optional locally and is used only
for api.github.com. Contribution cells come from GitHub's public profile calendar.
If either data source fails, exit before replacing any assets.
"""
import json
import os
from datetime import date, timedelta
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

USERNAME = 'Derixona'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def get(url):
    headers = {'User-Agent': f'{USERNAME}-profile-readme', 'Accept': 'application/vnd.github+json' if url.startswith('https://api.github.com/') else 'text/html'}
    token = os.environ.get('GITHUB_TOKEN', '')
    if token and url.startswith('https://api.github.com/'):
        headers['Authorization'] = f'Bearer {token}'
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return response.read().decode('utf-8')


class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag != 'td' or 'data-date' not in attrs or 'data-level' not in attrs:
            return
        day = date.fromisoformat(attrs['data-date'])
        level = int(attrs['data-level'])
        if 0 <= level <= 4:
            self.days[day] = level


def text(x, y, label, size=18, color='#101a2d', weight=400, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" {extra}>{escape(str(label))}</text>'


def wrap(width, height, title, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><g font-family="Segoe UI,Arial,sans-serif">{body}</g></svg>'


def main():
    profile = json.loads(get(f'https://api.github.com/users/{USERNAME}'))
    if profile.get('login', '').casefold() != USERNAME.casefold():
        raise RuntimeError('Unexpected GitHub profile response')
    repos = []
    page = 1
    while True:
        batch = json.loads(get(f'https://api.github.com/users/{USERNAME}/repos?per_page=100&page={page}'))
        if not isinstance(batch, list):
            raise RuntimeError('Unexpected repository response')
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    originals = [r for r in repos if not r['fork']]
    languages = sorted({r['language'] for r in originals if r.get('language')})
    parser = CalendarParser()
    parser.feed(get(f'https://github.com/users/{USERNAME}/contributions'))
    if len(parser.days) < 300:
        raise RuntimeError('GitHub calendar unavailable or its markup changed; keeping previous artwork')

    body = '<rect x="1" y="1" width="1198" height="190" rx="18" fill="#ffffff" stroke="#dce6f4"/>'
    for x, value, label, note in [
        (28, profile['public_repos'], 'PUBLIC REPOSITORIES', 'Public repositories on GitHub'),
        (428, len(originals), 'NON-FORK REPOSITORIES', 'Profile repository included'),
        (828, ' + '.join(languages[:3]) or 'Not listed', 'PRIMARY LANGUAGES', 'From non-fork repository metadata'),
    ]:
        body += text(x, 36, label, 12, '#0758e8', 700, 'letter-spacing="1.4"')
        body += text(x, 104, value, 38 if isinstance(value, str) else 54, '#101a2d', 750)
        body += text(x, 151, note, 15, '#62718a')
    stats = wrap(1200, 192, f'{USERNAME}: {profile["public_repos"]} public repositories; {len(originals)} non-fork repositories. Primary repository languages: {", ".join(languages)}.', body)

    days = parser.days
    first, last = min(days), max(days)
    # The public calendar may contain a few leading/trailing days; use the
    # last 53 weeks without inventing counts or interpolating missing data.
    start = first - timedelta(days=(first.weekday()+1) % 7)
    if (last-start).days // 7 > 52:
        start += timedelta(weeks=(last-start).days//7 - 52)
    colors = ['#edf4ff', '#bbd5ff', '#81b2ff', '#377eec', '#0758e8']
    body = '<rect x="1" y="1" width="1198" height="244" rx="18" fill="#ffffff" stroke="#dce6f4"/>'
    body += text(28, 35, 'CONSISTENCY, ONE CONTRIBUTION AT A TIME.', 13, '#0758e8', 700, 'letter-spacing="1.5"')
    body += text(28, 62, 'Public profile calendar · intensity levels reported by GitHub', 16, '#62718a')
    for row, label in [(1, 'Mon'), (3, 'Wed'), (5, 'Fri')]:
        body += text(28, 96+row*18, label, 12, '#62718a')
    for day, level in sorted(days.items()):
        offset = (day-start).days
        if offset < 0:
            continue
        col, row = divmod(offset, 7)
        x, y = 86+col*20, 82+row*18
        if col > 52:
            continue
        body += f'<rect x="{x}" y="{y}" width="15" height="14" rx="3" fill="{colors[level]}"><title>{day.isoformat()}: GitHub contribution level {level} of 4</title></rect>'
    body += text(28, 225, 'Live profile → github.com/Derixona', 13, '#62718a')
    body += text(953, 225, 'Less', 12, '#62718a')
    for i, color in enumerate(colors):
        body += f'<rect x="{990+i*22}" y="213" width="15" height="14" rx="3" fill="{color}"/>'
    body += text(1112, 225, 'More', 12, '#62718a')
    activity = wrap(1200, 246, f'{USERNAME} contribution intensity calendar. GitHub is the source of truth; this snapshot refreshes through the profile workflow.', body)
    # All reads and rendering succeed before either tracked output is replaced.
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / 'profile-stats.svg').write_text(stats, encoding='utf-8')
    (ASSETS / 'activity.svg').write_text(activity, encoding='utf-8')
    print('Refreshed profile-stats.svg and activity.svg from public GitHub data.')


if __name__ == '__main__':
    main()
