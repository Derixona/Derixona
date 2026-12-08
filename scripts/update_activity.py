#!/usr/bin/env python3
"""Refresh repository stats using GitHub's public API; no calendar is generated.

Uses Python's standard library. GITHUB_TOKEN is optional locally and is used only
for api.github.com. Failed reads leave the previous stats image unchanged.
"""
import json
import os
from html import escape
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

    ASSETS.mkdir(exist_ok=True)
    (ASSETS / 'profile-stats.svg').write_text(stats, encoding='utf-8')
    print('Refreshed profile-stats.svg from public GitHub data.')


if __name__ == '__main__':
    main()
