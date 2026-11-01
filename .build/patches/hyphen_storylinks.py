# Story-level click tracking for Hyphen newsletters. Run before build.sh, after hyphen_tracking.py. Safe to run twice.
# Usage: python3 hyphen_storylinks.py <kit folder>      e.g. rehyphen   |   btl
# Each story link in the client email now points to its own small page:
#   https://www.hyphenbrands.com/<newsletter>/<issue>/s/<sector-or-topic>/<nn>-<headline-words>.html
# That page records the visit (Metricool + Google Analytics) and forwards the reader straight to the story
# on the issue page. Metricool's page views then show clicks per story and per sector/topic tag,
# which the Hyphen Newsletter Scorecard reads. The pages are written into out/web/... so they ship in the website zip.
import sys, os
D = sys.argv[1]
p = os.path.join(D, "gen.py")
s = open(p).read()
if "def _story_path(" in s:
    print("story links already added"); sys.exit(0)

helper = '''
import re as _re_sl
def _sl_slug(t, n=0):
    w = _re_sl.sub(r"[^a-z0-9]+", "-", str(t).lower()).strip("-").split("-")
    return "-".join(w[:n] if n else w) or "story"
def _story_path(i, s):
    return f"s/{_sl_slug(s.get('tag','story'))}/{i:02d}-{_sl_slug(s['headline'], 6)}.html"
'''
anchor = 'teasers = ""'
if anchor not in s:
    print("WARNING: teaser loop not found in gen.py; story links not added"); sys.exit(1)
s = s.replace(anchor, helper + anchor, 1)
n = s.count('href="{WEB}#shift-{i}"')
s = s.replace('href="{WEB}#shift-{i}"', 'href="{WEB}{_story_path(i, s)}"')

stub = r'''
# --- story link pages (hyphen_storylinks) ---
_sl_dir = os.path.join(OUT, "web", WEB.split("hyphenbrands.com/", 1)[1].rstrip("/"))
_sl_tpl = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>{title}</title><link rel="canonical" href="{web}">
<noscript><meta http-equiv="refresh" content="0;url=../../#shift-{i}"></noscript>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-C6SJ3L5WW0"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","G-C6SJ3L5WW0");</script>
<script>var go=function(){{location.replace("../../"+location.search+"#shift-{i}")}};setTimeout(go,900);
(function(){{var c=document.createElement("script");c.src="https://tracker.metricool.com/resources/be.js";
c.onload=function(){{try{{beTracker.t({{hash:"a8c0e5f09609b79936d709f9c3f7fd8f"}})}}catch(e){{}}setTimeout(go,250)}};c.onerror=go;document.head.appendChild(c)}})();</script>
<style>body{{font-family:Montserrat,Arial,sans-serif;margin:40px 20px;color:#111}}a{{color:#111}}</style></head>
<body><p>Opening the story… <a href="../../#shift-{i}">continue</a></p></body></html>"""
for _i, _s in enumerate(BM["shifts"], 1):
    _rel = _story_path(_i, _s)
    _f = os.path.join(_sl_dir, _rel)
    os.makedirs(os.path.dirname(_f), exist_ok=True)
    open(_f, "w").write(_sl_tpl.format(title=_s["headline"].replace("&", "&amp;").replace("<", "&lt;"), web=WEB, i=_i))
'''
s = s.rstrip("\n") + "\n" + stub
open(p, "w").write(s)
print(f"story links added ({n} links rewritten)")
