"""Small stand-in for ffuf (not installed here): tries names + extensions and prints hits with status 200. usage: dirfuzz.py <base url> <wordlist> <ext>"""
import sys, urllib.request, urllib.error
base, wl, ext = sys.argv[1], sys.argv[2], sys.argv[3]; tried = 0
for w in open(wl).read().split():
    for name in (w, w + ext):
        tried += 1
        try:
            r = urllib.request.urlopen(f'{base}/{name}'); print(f'{name:<20} [Status: {r.status}, Size: {len(r.read())}]')
        except urllib.error.HTTPError: pass
print(f'requests sent: {tried}')
