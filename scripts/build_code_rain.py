#!/usr/bin/env python3
"""Generate a GitHub-compatible decorative blue code-rain SVG, without scripts.

Deterministic output; no network or third-party dependencies. Animation is CSS
inside the SVG, not JavaScript. Reduced-motion users get a static composition.
"""
from html import escape
from pathlib import Path
import random

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def build(static=False):
    rng = random.Random(731)
    width, height = 1200, 360
    alphabet = '01010101{}[]<>/;:=+-GOpyABCDEF789'
    body = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">Derixona — animated blue code rain</title>
<desc id="desc">Decorative terminal-style code streams falling from top to bottom on a dark background. This is not a contribution chart. Reduced-motion preferences show a still composition.</desc>
<defs>
  <clipPath id="panel"><rect x="1" y="1" width="1198" height="358" rx="18"/></clipPath>
  <clipPath id="rain-area"><rect x="16" y="57" width="1168" height="251"/></clipPath>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 0h4" stroke="#4c9cff" stroke-opacity=".035"/></pattern>
  <linearGradient id="edge-fade" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#0d1524"/><stop offset=".12" stop-color="#0d1524" stop-opacity="0"/><stop offset=".85" stop-color="#0d1524" stop-opacity="0"/><stop offset="1" stop-color="#0d1524"/></linearGradient>
  <filter id="head-glow" x="-120%" y="-120%" width="340%" height="340%"><feGaussianBlur stdDeviation="1.5" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<style>
  .stream {{ animation: fall var(--duration) linear infinite; animation-delay: var(--delay); }}
  @keyframes fall {{ from {{ transform: translateY(-420px); }} to {{ transform: translateY(375px); }} }}
  @media (prefers-reduced-motion: reduce) {{ .stream {{ animation: none; transform: translateY(var(--rest)); }} }}
</style>
<g clip-path="url(#panel)">
  <rect width="1200" height="360" fill="#0d1524"/>
  <rect width="1200" height="360" fill="url(#scan)"/>
  <path d="M0 51h1200M0 311h1200" stroke="#263a56"/>
  <g font-family="Consolas,'Liberation Mono',monospace">
    <circle cx="29" cy="28" r="4" fill="#63a0ff"/>
    <text x="45" y="33" font-size="15" fill="#a8caff">derixona@github:~ / code-stream</text>
    <text x="1170" y="33" text-anchor="end" font-size="12" letter-spacing="1.5" fill="#63a0ff">BACKEND / SECURITY</text>
  </g>
  <g clip-path="url(#rain-area)" font-family="Consolas,'Liberation Mono',monospace" text-anchor="middle" font-size="15">''']
    for col in range(46):
        x = 29 + col * 25.4
        length = rng.randint(10, 21)
        duration = round(rng.uniform(3.8, 8.5), 2)
        delay = -round(rng.uniform(0, duration), 2)
        rest = rng.randint(-220, 140)
        body.append(f'<g class="stream" style="--duration:{duration}s;--delay:{delay}s;--rest:{rest}px">')
        for row in range(length):
            char = escape(rng.choice(alphabet))
            fraction = (row + 1) / length
            color = '#e3efff' if row == length-1 else '#81b2ff' if row >= length-3 else '#4c9cff' if row >= length-6 else '#0758e8'
            opacity = 1 if row == length-1 else round(.12 + .8 * fraction ** 1.8, 2)
            glow = ' filter="url(#head-glow)"' if row == length-1 else ''
            body.append(f'<text x="{x:.1f}" y="{row*19}" fill="{color}" opacity="{opacity}"{glow}>{char}</text>')
        body.append('</g>')
    body.append('''  </g>
  <rect x="16" y="57" width="1168" height="251" fill="url(#edge-fade)" pointer-events="none"/>
  <g font-family="Consolas,'Liberation Mono',monospace" font-size="12">
    <text x="28" y="340" fill="#8bb8ff" letter-spacing="2">BUILD. SECURE. IMPROVE.</text>
    <text x="1172" y="340" fill="#627eaa" text-anchor="end">// always learning</text>
  </g>
</g>
<rect x=".5" y=".5" width="1199" height="359" rx="18" fill="none" stroke="#263a56"/>
</svg>''')
    result = '\n'.join(body)
    if static:
        result = result.replace('animation: fall var(--duration) linear infinite; animation-delay: var(--delay);', 'animation: none; transform: translateY(var(--rest));')
    return result


if __name__ == '__main__':
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / 'code-rain.svg').write_text(build(), encoding='utf-8')
    (ASSETS / 'code-rain-static.svg').write_text(build(static=True), encoding='utf-8')
    print('Built blue code rain and its static reduced-motion fallback.')
