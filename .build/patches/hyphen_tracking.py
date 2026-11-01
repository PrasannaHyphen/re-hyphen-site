# Measurement for Hyphen newsletters. Run before build.sh, after the other patches. Safe to run twice.
# Usage: python3 hyphen_tracking.py <kit folder> <campaign prefix>   e.g. rehyphen re-hyphen   |   btl between-the-lines
# 1) Adds the site's Google Analytics (G-C6SJ3L5WW0) and Metricool tags to the newsletter web pages, so visits count.
# 2) Tags every hyphenbrands.com link in the client email with utm_source=newsletter, utm_medium=email,
#    utm_campaign=<prefix>-<issue slug>, so clicks are credited to the right newsletter and issue.
# 3) Fixes inject.py so the web page's drawing script never picks up PDF-only steps.
import sys, os
D, PREFIX = sys.argv[1], sys.argv[2]
TAGS = ('<!-- hyphen-tracking --><script async src="https://www.googletagmanager.com/gtag/js?id=G-C6SJ3L5WW0"></script>'
        '<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","G-C6SJ3L5WW0");</script>'
        '<script>function loadScript(a){{var b=document.getElementsByTagName("head")[0],c=document.createElement("script");c.type="text/javascript",'
        'c.src="https://tracker.metricool.com/resources/be.js",c.onreadystatechange=a,c.onload=a,b.appendChild(c)}}'
        'loadScript(function(){{beTracker.t({{hash:"a8c0e5f09609b79936d709f9c3f7fd8f"}})}});</script>')

def rd(f): return open(os.path.join(D, f)).read()
def wr(f, s): open(os.path.join(D, f), "w").write(s)

for f in ("gen_web.py", "gen_archive.py"):
    s = rd(f)
    if "hyphen-tracking" not in s:
        i = s.find("</head>")
        if i < 0: print("WARNING: no </head> in", f)
        else: wr(f, s[:i] + TAGS + s[i:])

s = rd("gen.py")
if "def _utm(" not in s:
    helper = ('\nimport re as _re\n'
              'def _utm(h):\n'
              '    camp = "' + PREFIX + '-" + BM["slug"]\n'
              '    def f(m):\n'
              '        u = m.group(1)\n'
              '        if "utm_" in u: return m.group(0)\n'
              '        base, _, frag = u.partition("#")\n'
              '        base += ("&" if "?" in base else "?") + "utm_source=newsletter&utm_medium=email&utm_campaign=" + camp\n'
              '        return \'href="\' + base + ("#" + frag if frag else "") + \'"\'\n'
              '    return _re.sub(r\'href="(https://(?:www\\.)?hyphenbrands\\.com[^"]*)"\', f, h)\n')
    a = 'open(f"{OUT}/client_email.html", "w").write(client)'
    if a in s:
        s = s.replace(a, helper + 'open(f"{OUT}/client_email.html", "w").write(_utm(client))', 1); wr("gen.py", s)
    else: print("WARNING: client email write not found in gen.py")

s = rd("inject.py")
old = "body = js[js.index('await p.evaluate(() => {') + len('await p.evaluate(() => {'):js.index('  });\\n  await p.pdf')]"
new = ("st = js.index('await p.evaluate(() => {', js.index('// Replace CSS-gradient devices'))\n"
       "body = js[st + len('await p.evaluate(() => {'):js.index('  });\\n  await p.pdf')]")
if old in s: wr("inject.py", s.replace(old, new))
elif "Replace CSS-gradient devices" not in s: print("WARNING: inject.py anchor not found")
print("tracking added")
