#!/usr/bin/env python3
"""Build the profile's self-contained SVG artwork. Standard library only."""
from pathlib import Path
from html import escape

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
BLUE, INK, MUTED, LINE = '#0758e8', '#101a2d', '#62718a', '#dce6f4'


def text(x, y, value, size=20, color=INK, weight=400, extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" {extra}>{escape(value)}</text>'


def svg(name, width, height, content, title):
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
<title id="title">{escape(title)}</title>
<g font-family="'Segoe UI',Arial,sans-serif">{content}</g></svg>''', encoding='utf-8')


def pill(x, y, label, width=None, dark=False):
    width = width or 24 + len(label) * 10
    return f'<rect x="{x}" y="{y}" width="{width}" height="32" rx="16" fill="{BLUE if dark else "#edf4ff"}"/>' + text(x+12, y+22, label, 14, '#ffffff' if dark else BLUE, 600)


def build():
    # Main banner: editorial typography + a small terminal, using the live
    # portfolio's exact light-theme palette. No external fonts or scripts.
    body = '''<defs><linearGradient id="wash" x2="1" y2="1"><stop stop-color="#ffffff"/><stop offset="1" stop-color="#e3efff"/></linearGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#0758e8" stroke-opacity=".06"/></pattern></defs>
<rect x="1" y="1" width="1198" height="438" rx="25" fill="url(#wash)" stroke="#dce6f4"/>
<rect x="715" y="1" width="484" height="438" rx="25" fill="url(#grid)"/>
<rect x="42" y="40" width="36" height="4" rx="2" fill="#0758e8"/>'''
    body += text(91, 48, 'BACKEND ENGINEERING / SECURITY', 15, BLUE, 700, 'letter-spacing="2"')
    body += text(42, 133, 'Ogaba Gabriel', 67, INK, 750, 'letter-spacing="-2.5"')
    body += text(42, 204, 'Eko’Owiocho', 67, INK, 750, 'letter-spacing="-2.5"')
    body += text(44, 253, 'Backend Developer & Cybersecurity Enthusiast', 23, BLUE, 650)
    body += text(44, 299, 'I build reliable backend systems and explore', 21, '#34445f')
    body += text(44, 329, 'the security of modern digital infrastructure.', 21, '#34445f')
    body += pill(44, 365, 'Go', 56, True) + pill(110, 365, 'Python', 86) + pill(206, 365, 'PostgreSQL', 126) + pill(342, 365, 'Linux', 78)
    body += '''<rect x="750" y="95" width="408" height="256" rx="18" fill="#101a2d"/>
<path d="M750 143h408" stroke="#263a56"/>
<circle cx="773" cy="120" r="4" fill="#4c9cff"/><circle cx="789" cy="120" r="4" fill="#62718a"/><circle cx="805" cy="120" r="4" fill="#62718a"/>'''
    body += text(828, 125, '~/engineering', 15, '#c5d1e5', 500)
    for y, line, color in [(181, 'package main', '#8bb8ff'), (215, 'func buildSystem() {', '#f2f6ff'), (248, '  designWithCare()', '#c5d1e5'), (281, '  testAndImprove()', '#c5d1e5'), (314, '}', '#f2f6ff')]:
        body += text(774, y, line, 18, color, 500, 'font-family="Consolas,monospace"')
    body += text(758, 387, 'BUILD.', 16, BLUE, 750, 'letter-spacing="2"') + text(848, 387, 'SECURE.', 16, BLUE, 750, 'letter-spacing="2"') + text(968, 387, 'IMPROVE.', 16, BLUE, 750, 'letter-spacing="2"')
    svg('banner.svg', 1200, 440, body, 'Ogaba Gabriel Eko’Owiocho — Backend Developer & Cybersecurity Enthusiast')

    for num, name, title, sub in [
        ('01', 'about', 'About me', 'THE PERSON BEHIND THE CODE'),
        ('02', 'toolbox', 'My toolbox', 'BUILD / CONNECT / TEST'),
        ('03', 'work', 'Featured work', 'LEARNING THROUGH BUILDING'),
        ('04', 'direction', 'Where I’m headed', 'DEEPER SYSTEMS. SAFER SOFTWARE.'),
        ('05', 'activity', 'GitHub at a glance', 'PUBLIC WORK / REAL ACTIVITY'),
        ('06', 'contact', 'Let’s connect', 'GOOD WORK STARTS WITH A CONVERSATION'),
    ]:
        content = f'<rect x="1" y="1" width="1198" height="86" rx="14" fill="#f7faff" stroke="{LINE}"/><rect x="18" y="18" width="50" height="50" rx="12" fill="{BLUE}"/>'
        content += text(31, 51, num, 22, '#ffffff', 700) + text(86, 39, title, 25, INK, 700)
        content += text(87, 65, sub, 11, MUTED, 600, 'letter-spacing="1.6"')
        content += f'<path d="M1098 44h72m-13-12 13 12-13 12" stroke="{BLUE}" stroke-width="2" fill="none"/>'
        svg(f'h-{name}.svg', 1200, 88, content, f'{num} — {title}')
        mobile = f'<rect x="1" y="1" width="598" height="86" rx="14" fill="#f7faff" stroke="{LINE}"/><rect x="18" y="18" width="50" height="50" rx="12" fill="{BLUE}"/>'
        mobile += text(31, 51, num, 22, '#ffffff', 700) + text(86, 39, title, 25, INK, 700)
        mobile += text(87, 65, sub, 10, MUTED, 600, 'letter-spacing=".8"')
        svg(f'h-{name}-mobile.svg', 600, 88, mobile, f'{num} — {title}')

    body = f'<rect x="1" y="1" width="1198" height="318" rx="18" fill="#ffffff" stroke="{LINE}"/>'
    columns = [
        (28, 'BACKEND & DATA', '{ }', [('Go', 'Server-side development'), ('Python', 'Applications & scripting'), ('PostgreSQL', 'Relational databases'), ('REST APIs', 'Service interfaces')]),
        (426, 'SYSTEMS & SECURITY', '>_', [('Linux', 'Everyday systems practice'), ('Networking', 'How systems communicate'), ('Security testing', 'Hands-on lab practice'), ('Git & GitHub', 'Version control & collaboration')]),
        (824, 'WEB FUNDAMENTALS', '</>', [('HTML5', 'Semantic page structure'), ('CSS3', 'Responsive presentation'), ('JavaScript', 'Browser interactions'), ('Testing', 'Checks that support reliability')]),
    ]
    for x, title, mark, rows in columns:
        body += text(x, 41, title, 13, BLUE, 700, 'letter-spacing="1.4"')
        for i, (label, desc) in enumerate(rows):
            y = 66+i*59
            body += f'<rect x="{x}" y="{y}" width="348" height="48" rx="10" fill="#f7faff"/>'
            body += text(x+14, y+20, label, 17, INK, 650) + text(x+14, y+38, desc, 12, MUTED)
    svg('toolbox.svg', 1200, 320, body, 'Backend and data: Go, Python, PostgreSQL, REST APIs. Systems and security: Linux, networking, security testing, Git and GitHub. Web fundamentals: HTML5, CSS3, JavaScript, testing.')

    cards = [
        ('richsteve', '01 / SCHOOL PLATFORM', 'Richsteve Academy', 'Go school-management application', ['Role-based portals, results and attendance.', 'School fee payments with Paystack integration.', 'A practical focus on access control and testing.'], ['Go', 'PostgreSQL', 'Paystack'], '{ }'),
        ('task-tracker', '02 / COMMAND-LINE TOOL', 'Task Tracker', 'A focused Go CLI project', ['Manage and track tasks from the terminal.', 'Practice in application structure', 'and building useful command-line tools.'], ['Go', 'CLI'], '>_'),
        ('campusflow', '03 / TEAM PROJECT', 'CampusFlow Helpdesk', 'Python campus-support ticketing', ['My initial work: ticket creation, category', 'validation, priority rules and ticket unit tests.', 'Built collaboratively through iterative sprints.'], ['Python', 'Validation', 'Unit tests'], '#'),
        ('lost-island', '04 / PYTHON PRACTICE', 'Lost Island', 'Learning through a small Python project', ['A fundamentals project using input,', 'conditionals, loops and lists.', 'Small steps toward clearer program logic.'], ['Python', 'Fundamentals'], 'Py'),
    ]
    for name, category, title, subtitle, desc, tags, mark in cards:
        body = f'<rect x="1" y="1" width="582" height="312" rx="18" fill="#ffffff" stroke="{LINE}"/><rect x="1" y="1" width="582" height="5" rx="2" fill="{BLUE}"/>'
        body += text(26, 41, category, 11, BLUE, 700, 'letter-spacing="1.4"')
        body += f'<rect x="508" y="22" width="48" height="43" rx="11" fill="#edf4ff"/>' + text(519, 51, mark, 20, BLUE, 700)
        body += text(26, 90, title, 32, INK, 750, 'letter-spacing="-.9"') + text(27, 120, subtitle, 16, MUTED)
        for i, line in enumerate(desc):
            body += text(27, 163+i*24, line, 16, '#34445f')
        x = 26
        for tag in tags:
            width = 24+len(tag)*9
            body += pill(x, 243, tag, width)
            x += width+8
        body += text(27, 299, 'VIEW REPOSITORY', 11, BLUE, 700, 'letter-spacing="1.2"')
        body += text(539, 298, '↗', 22, BLUE)
        svg(f'card-{name}.svg', 584, 314, body, f'{title} — {subtitle}. {" ".join(desc)}')

    body = f'<rect x="1" y="1" width="1198" height="226" rx="18" fill="#f7faff" stroke="{LINE}"/>'
    for x, num, title, lines in [
        (26, '01', 'BUILD', ['Stronger Go backends', 'PostgreSQL & REST API design', 'Practical, useful applications']),
        (426, '02', 'STRENGTHEN', ['Validation & automated testing', 'Clear access-control boundaries', 'Reliable database operations']),
        (826, '03', 'EXPLORE', ['Linux & networking', 'Hands-on security labs', 'How services fail — and improve']),
    ]:
        body += text(x, 39, f'{num} / ONGOING FOCUS', 11, BLUE, 700, 'letter-spacing="1.4"')
        body += text(x, 82, title, 26, INK, 750)
        for i, line in enumerate(lines): body += text(x, 123+i*29, line, 17, '#34445f')
    svg('direction.svg', 1200, 228, body, 'Ongoing focus: build Go backends, PostgreSQL and REST APIs; strengthen validation, testing and access control; explore Linux, networking and security labs.')

    mobile = '<rect x="1" y="1" width="598" height="508" rx="22" fill="#f7faff" stroke="#dce6f4"/>'
    mobile += text(30, 48, 'BACKEND ENGINEERING / SECURITY', 14, BLUE, 700, 'letter-spacing="1"')
    mobile += text(28, 121, 'Ogaba Gabriel', 57, INK, 750, 'letter-spacing="-2"')
    mobile += text(28, 181, 'Eko’Owiocho', 57, INK, 750, 'letter-spacing="-2"')
    mobile += text(30, 230, 'Backend Developer &', 27, BLUE, 650)
    mobile += text(30, 264, 'Cybersecurity Enthusiast', 27, BLUE, 650)
    mobile += text(30, 320, 'I build reliable backend systems and', 22, '#34445f')
    mobile += text(30, 351, 'explore the security of modern', 22, '#34445f')
    mobile += text(30, 382, 'digital infrastructure.', 22, '#34445f')
    mobile += pill(30, 413, 'Go', 56, True) + pill(96, 413, 'Python', 86) + pill(192, 413, 'PostgreSQL', 126) + pill(328, 413, 'Linux', 78)
    mobile += text(30, 480, 'BUILD.   SECURE.   IMPROVE.', 14, BLUE, 700, 'letter-spacing="2"')
    svg('banner-mobile.svg', 600, 510, mobile, 'Ogaba Gabriel Eko’Owiocho — Backend Developer & Cybersecurity Enthusiast')

    mobile = f'<rect x="1" y="1" width="598" height="925" rx="18" fill="#ffffff" stroke="{LINE}"/>'
    for i, (_, title, mark, rows) in enumerate(columns):
        y0 = i * 302
        mobile += text(28, y0+37, title, 15, BLUE, 700, 'letter-spacing="1.4"')
        for j, (label, desc) in enumerate(rows):
            y = y0+56+j*59
            mobile += f'<rect x="28" y="{y}" width="544" height="49" rx="10" fill="#f7faff"/>'
            mobile += text(42, y+22, label, 19, INK, 650) + text(42, y+41, desc, 14, MUTED)
    svg('toolbox-mobile.svg', 600, 927, mobile, 'Backend, systems, security and web fundamentals toolkit')

    mobile = f'<rect x="1" y="1" width="598" height="570" rx="18" fill="#f7faff" stroke="{LINE}"/>'
    for i, (num, title, lines) in enumerate([
        ('01', 'BUILD', ['Stronger Go backends', 'PostgreSQL & REST API design', 'Practical, useful applications']),
        ('02', 'STRENGTHEN', ['Validation & automated testing', 'Clear access-control boundaries', 'Reliable database operations']),
        ('03', 'EXPLORE', ['Linux & networking', 'Hands-on security labs', 'How services fail — and improve']),
    ]):
        y = 30+i*180
        mobile += text(28, y, f'{num} / ONGOING FOCUS', 12, BLUE, 700, 'letter-spacing="1.4"')
        mobile += text(28, y+37, title, 27, INK, 750)
        for j, line in enumerate(lines): mobile += text(28, y+72+j*25, line, 19, '#34445f')
    svg('direction-mobile.svg', 600, 572, mobile, 'Build, strengthen and explore — my ongoing learning direction')

    for name, label, width in [('portfolio', 'PORTFOLIO  ↗', 164), ('email', 'EMAIL  ↗', 126), ('linkedin', 'LINKEDIN  ↗', 154), ('repos', 'REPOSITORIES  ↗', 192)]:
        body = f'<rect x="1" y="1" width="{width-2}" height="38" rx="8" fill="{BLUE}"/>'
        body += text(width/2, 26, label, 12, '#ffffff', 700, 'text-anchor="middle" letter-spacing="1"')
        svg(f'link-{name}.svg', width, 40, body, label)

    body = '<rect x="1" y="1" width="1198" height="128" rx="18" fill="#0758e8"/>'
    body += text(35, 56, 'Build. Secure. Improve.', 32, '#ffffff', 700, 'letter-spacing="-.6"')
    body += text(36, 91, 'Curious by design. Learning through practice.', 17, '#e3efff')
    body += text(1162, 76, 'DERIXONA / GITHUB', 13, '#ffffff', 600, 'text-anchor="end" letter-spacing="2"')
    svg('footer.svg', 1200, 130, body, 'Build. Secure. Improve. Curious by design. Learning through practice.')


if __name__ == '__main__':
    build()
