#!/usr/bin/env python3
"""Generates the four animated SVG graphics of the README (standard library only), in a flood canal style.
Run:  python3 make_assets.py   ->  banner.svg, trusted-header.svg, two-halves.svg, leaky-bucket.svg"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
MONO = "Consolas,'SFMono-Regular','Courier New',monospace"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
INK, WAT, ORG, YEL, GRN, RED, CARD, DIM, STEEL = '#e8fbff', '#2dd4ff', '#ff8a3d', '#ffd23f', '#4ade80', '#ff5470', '#0a222c', '#4f7f8f', '#9ec3cf'

STYLE = '''<style>
@keyframes pulse{0%,100%{opacity:.3}50%{opacity:1}}
@keyframes flow{to{stroke-dashoffset:-56}}
@keyframes wave{to{transform:translateX(-160px)}}
@keyframes drip{0%{transform:translateY(0);opacity:0}15%{opacity:1}100%{transform:translateY(60px);opacity:0}}
@keyframes lift{0%,100%{transform:translateY(0)}50%{transform:translateY(-34px)}}
@keyframes join{0%,100%{transform:translateX(0)}50%{transform:translateX(14px)}}
.pulse{animation:pulse 1.7s ease-in-out infinite}
.flow{stroke-dasharray:10 8;animation:flow 1.4s linear infinite}
.wave{animation:wave 4s linear infinite}
.drip{animation:drip 1.8s ease-in infinite}
.lift{animation:lift 5s ease-in-out infinite}
.join{animation:join 3s ease-in-out infinite}
</style>'''

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def text(x, y, s, size=14, fill=INK, weight='normal', anchor='start', family=MONO, spacing=0):
    sp = ' letter-spacing="%s"' % spacing if spacing else ''
    return '<text x="%.1f" y="%.1f" font-family="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s"%s>%s</text>' % (x, y, family, size, weight, fill, anchor, sp, esc(s))
def box(x, y, w, h, stroke=DIM, fill=CARD, r=10, sw=2, extra=''):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, r, fill, stroke, sw, extra)
def pill(x, y, w, h, label, fill, tc='#04141a', size=12):
    return '<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s"/>' % (x, y, w, h, h // 2, fill) + text(x + w / 2, y + h / 2 + size * 0.35, label, size, tc, 'bold', 'middle')
def defs():
    return ('<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#04141a"/><stop offset="1" stop-color="#0b2f3a"/></linearGradient>'
            '<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2dd4ff" stop-opacity=".85"/><stop offset="1" stop-color="#0a6e8a" stop-opacity=".9"/></linearGradient>'
            '<pattern id="ripple" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="13" cy="13" r="1.4" fill="#2a6f82" opacity=".45"/></pattern>'
            '<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#ff8a3d"/></marker>'
            '<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter></defs>')
def svg(w, h, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img">\n%s\n%s\n'
            '<rect width="%d" height="%d" rx="18" fill="url(#bg)"/><rect width="%d" height="%d" rx="18" fill="url(#ripple)"/>\n%s\n</svg>\n') % (w, h, w, h, STYLE, defs(), w, h, w, h, body)
def arrow(x1, y1, x2, y2, col=ORG):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3" class="flow" marker-end="url(#arr)"/>' % (x1, y1, x2, y2, col)
def wave_path(y, amp, x0=0, x1=1700, step=80):
    return 'M%d,%d ' % (x0, y) + ' '.join('Q%d,%d %d,%d' % (x + step / 2, y + (-amp if (x // step) % 2 == 0 else amp), x + step, y) for x in range(x0, x1, step)) + ' L%d,520 L%d,520 Z' % (x1, x0)

def banner():
    W, H = 1200, 440
    b = []
    # canal on the right: two walls, a gate that lifts, water level rising behind
    b.append('<clipPath id="cw"><rect x="700" y="170" width="460" height="230"/></clipPath>')
    b.append('<g clip-path="url(#cw)"><g class="wave"><path d="%s" fill="url(#water)" opacity=".9" transform="translate(700,170)"/></g></g>' % wave_path(80, 9, 0, 1700, 80))
    b.append('<rect x="680" y="150" width="24" height="270" fill="#17404d" stroke="%s" stroke-width="2"/>' % DIM)
    b.append('<rect x="1156" y="150" width="24" height="270" fill="#17404d" stroke="%s" stroke-width="2"/>' % DIM)
    b.append('<rect x="700" y="396" width="456" height="18" fill="#17404d" stroke="%s" stroke-width="2"/>' % DIM)
    # sluice gate in the middle, lifting
    b.append('<g class="lift"><rect x="906" y="128" width="46" height="170" rx="4" fill="#ff8a3d" stroke="#ffd23f" stroke-width="3"/>'
             '<line x1="906" y1="160" x2="952" y2="160" stroke="#04141a" stroke-width="3"/><line x1="906" y1="196" x2="952" y2="196" stroke="#04141a" stroke-width="3"/>'
             '<line x1="906" y1="232" x2="952" y2="232" stroke="#04141a" stroke-width="3"/></g>')
    b.append('<rect x="890" y="108" width="78" height="14" rx="4" fill="%s"/>' % STEEL)
    b.append('<circle cx="929" cy="92" r="9" fill="%s" class="pulse"/><circle cx="929" cy="92" r="22" fill="%s" opacity=".4" filter="url(#blur)" class="pulse"/>' % (YEL, YEL))
    b.append(text(58, 96, 'RUHR WEB', 62, WAT, '800', 'start', SANS, 4))
    b.append(text(58, 152, '+ CLOUD', 62, ORG, '800', 'start', SANS, 4))
    b.append(text(60, 200, 'Three small services, three small mistakes: a header that the client', 18, '#bfe3ec', 'normal', 'start', SANS))
    b.append(text(60, 226, 'decides, a flag in two halves and a bucket that lists itself.', 18, '#bfe3ec', 'normal', 'start', SANS))
    x = 60
    for lab, col, w in (('WEB / ICS', WAT, 100), ('WEB / MISC', YEL, 106), ('CLOUD', ORG, 80)):
        b.append(pill(x, 258, w, 30, lab, col)); x += w + 10
    b.append(text(60, 334, '550 points', 30, INK, 'bold', 'start', SANS, 1))
    b.append(text(60, 400, 'exploitcartel', 14, '#3f7183', 'bold'))
    return svg(W, H, '\n'.join(b))

def trusted_header():
    W, H = 1100, 520
    b = [text(40, 52, 'THE SERVER TRUSTS A HEADER THE CLIENT WRITES', 23, INK, '800', 'start', SANS, 2),
         text(40, 80, 'X-Operator-Level is read from the request, so anyone can claim to be the chief engineer', 14.5, DIM, 'normal', 'start', SANS)]
    steps = [('1', 'GET /', 'HTML comment shows', 'X-Operator-Level: CHIEF-ENGINEER', YEL),
             ('2', 'GET /api/commands', 'returns a JWT whose', 'payload holds the command', WAT),
             ('3', 'POST /api/execute', 'with the header and the token', '-> session_token + cookie', ORG),
             ('4', 'POST /api/scada/', 'emergency-override with the', 'cookie -> flag', GRN)]
    w = 238; gap = (1020 - 4 * w) / 3
    for i, (n, l1, l2, l3, col) in enumerate(steps):
        x = 40 + i * (w + gap)
        b.append(box(x, 112, w, 128, col, CARD, 12, 2.5))
        b.append('<circle cx="%d" cy="136" r="14" fill="%s"/>' % (x + 24, col)); b.append(text(x + 24, 142, n, 15, '#04141a', 'bold', 'middle'))
        b.append(text(x + 46, 141, l1, 13.5, col, 'bold'))
        b.append(text(x + 16, 176, l2, 12, '#bfe3ec')); b.append(text(x + 16, 198, l3, 11.5, INK, 'bold'))
        if i < 3: b.append(arrow(x + w + 3, 176, x + w + gap - 6, 176, col))
    # the two requests compared
    b.append(text(40, 282, 'the same request, with and without the header', 14, STEEL, 'bold'))
    b.append(box(40, 298, 500, 150, RED, CARD, 12, 2.5))
    b.append(text(60, 328, 'POST /api/execute', 14, RED, 'bold'))
    b.append(text(60, 354, 'Authorization: Bearer <token>', 12.5, '#bfe3ec'))
    b.append(text(60, 380, '(no X-Operator-Level)', 12.5, '#bfe3ec'))
    b.append(text(60, 418, '403  operator level required', 14, RED, 'bold'))
    b.append(box(560, 298, 500, 150, GRN, CARD, 12, 2.5))
    b.append(text(580, 328, 'POST /api/execute', 14, GRN, 'bold'))
    b.append(text(580, 354, 'Authorization: Bearer <token>', 12.5, '#bfe3ec'))
    b.append(text(580, 380, 'X-Operator-Level: CHIEF-ENGINEER', 12.5, YEL, 'bold'))
    b.append(text(580, 418, '200  session_token + Set-Cookie', 14, GRN, 'bold'))
    b.append(text(40, 486, 'fix: decide the level on the server from the authenticated identity, never from a request header', 13.5, GRN, 'bold'))
    return svg(W, H, '\n'.join(b))

def two_halves():
    W, H = 1100, 470
    b = [text(40, 52, 'A FLAG IN TWO HALVES', 24, INK, '800', 'start', SANS, 3),
         text(40, 80, 'one half hides in a picture, the other behind a path that robots.txt wanted to keep quiet', 14.5, DIM, 'normal', 'start', SANS)]
    # left half: notes.txt
    b.append(box(40, 112, 470, 170, YEL, CARD, 14, 2.5))
    b.append(text(60, 142, 'half 1: /secret-kohlekeller/notes.txt', 14, YEL, 'bold'))
    b.append(text(60, 172, 'robots.txt:  Disallow: /secret-kohlekeller/', 12.5, '#bfe3ec'))
    b.append(text(60, 196, 'ffuf or dirfuzz finds notes.txt (HTTP 200)', 12.5, '#bfe3ec'))
    b.append(text(60, 226, 'RUNTQ19BTHs0MGI3OTliODVjMTE=', 13.5, INK, 'bold'))
    b.append(text(60, 252, 'base64 -d  ->  ECSC_AL{40b799b85c11', 14, YEL, 'bold'))
    # right half: EXIF
    b.append(box(590, 112, 470, 170, WAT, CARD, 14, 2.5))
    b.append(text(610, 142, 'half 2: the Artist field of ruhr.jpg', 14, WAT, 'bold'))
    b.append(text(610, 172, 'wget ruhr.jpg, then exiftool', 12.5, '#bfe3ec'))
    b.append(text(610, 196, 'the picture itself shows nothing', 12.5, '#bfe3ec'))
    b.append(text(610, 226, 'Artist : 4ffc80fbb67003ad0af6}', 13.5, INK, 'bold'))
    b.append(text(610, 252, 'the end of the flag, with the brace', 14, WAT, 'bold'))
    # joining
    b.append('<path d="M275,286 L275,318 L420,318 L420,336" fill="none" stroke="%s" stroke-width="3" class="flow"/>' % YEL)
    b.append('<path d="M825,286 L825,318 L680,318 L680,336" fill="none" stroke="%s" stroke-width="3" class="flow"/>' % WAT)
    b.append('<g class="join"><rect x="250" y="340" width="310" height="52" rx="10" fill="#1a3a14" stroke="%s" stroke-width="3"/></g>' % GRN)
    b.append(text(405, 374, 'ECSC_AL{40b799b85c11', 15, YEL, 'bold', 'middle'))
    b.append('<g><rect x="560" y="340" width="290" height="52" rx="10" fill="#0b3a48" stroke="%s" stroke-width="3"/></g>' % GRN)
    b.append(text(705, 374, '4ffc80fbb67003ad0af6}', 15, WAT, 'bold', 'middle'))
    b.append(text(550, 428, '20 characters + 21 characters = 41 characters, the whole flag', 13, GRN, 'bold', 'middle'))
    b.append(text(550, 452, 'ECSC_AL{40b799b85c114ffc80fbb67003ad0af6}', 14.5, INK, 'bold', 'middle'))
    return svg(W, H, '\n'.join(b))

def leaky_bucket():
    W, H = 1100, 470
    b = [text(40, 52, 'A BUCKET THAT LISTS ITSELF', 24, INK, '800', 'start', SANS, 3),
         text(40, 80, 'directory listing is on, and a backup file sits in the public path', 14.5, DIM, 'normal', 'start', SANS)]
    # bucket
    b.append('<path d="M70,140 L250,140 L226,300 L94,300 Z" fill="#0b3a48" stroke="%s" stroke-width="3"/>' % WAT)
    b.append('<ellipse cx="160" cy="140" rx="90" ry="14" fill="#0e4a5c" stroke="%s" stroke-width="3"/>' % WAT)
    b.append('<path d="M90,190 Q125,176 160,190 T230,190 L226,300 L94,300 Z" fill="url(#water)" opacity=".85" class="pulse"/>')
    b.append(text(160, 250, '/assets/', 17, INK, 'bold', 'middle'))
    for i, dx in enumerate((118, 160, 204)):
        b.append('<circle cx="%d" cy="304" r="5" fill="%s" class="drip" style="animation-delay:%.1fs"/>' % (dx, WAT, i * 0.55))
    b.append(text(160, 350, 'public bucket', 13, STEEL, 'bold', 'middle'))
    # listing
    b.append(arrow(268, 220, 340, 220, ORG))
    b.append(box(350, 112, 330, 190, ORG, CARD, 12, 2.5))
    b.append(text(366, 142, 'curl -s http://.../assets/', 13, ORG, 'bold'))
    b.append(text(366, 172, 'Index of /assets/', 13.5, INK, 'bold'))
    b.append(text(366, 200, 'logo.png', 13, '#bfe3ec')); b.append(text(366, 224, 'style.css', 13, '#bfe3ec'))
    b.append(box(358, 236, 314, 30, RED, '#2a1218', 6, 2.5, ' class="pulse"'))
    b.append(text(366, 256, 'backup_confidential_2026.txt.bak', 12.5, RED, 'bold'))
    # download
    b.append(arrow(688, 220, 748, 220, ORG))
    b.append(box(758, 112, 302, 190, GRN, CARD, 12, 2.5))
    b.append(text(774, 142, 'curl -s .../assets/backup...bak', 12.5, GRN, 'bold'))
    b.append(text(774, 182, 'RuhrCloud GmbH backup', 13, '#bfe3ec'))
    b.append(text(774, 212, 'flag: ECSC_AL{85bd74a3723d', 13.5, INK, 'bold'))
    b.append(text(774, 238, '43988a07b0f34afa2454}', 13.5, INK, 'bold'))
    b.append(text(774, 280, 'no password, no signature', 12, GRN, 'bold'))
    # fixes
    b.append(text(40, 398, 'fixes', 14, STEEL, 'bold'))
    for i, (t, col) in enumerate((('turn off directory listing', GRN), ('turn off public read access', GRN), ('no backup files in a public path', GRN))):
        b.append(pill(40 + i * 296, 412, 276, 30, t, col))
    return svg(W, H, '\n'.join(b))

if __name__ == '__main__':
    for n, f in (('banner.svg', banner), ('trusted-header.svg', trusted_header), ('two-halves.svg', two_halves), ('leaky-bucket.svg', leaky_bucket)):
        open(os.path.join(HERE, n), 'w', encoding='utf-8').write(f()); print('wrote', n)
