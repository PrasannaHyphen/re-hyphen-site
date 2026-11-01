# Adds a grey circle with a line-drawing icon under each story's sub-headline (web page and PDF).
# Usage: python3 hyphen_icons.py <kit folder> hyphen_icons_data.py   e.g. rehyphen   (run before build.sh; safe to run twice)
# The icon comes from the shift's "icon" field (a key of ICONS), else is chosen from the tag/headline.
import sys, os
D = sys.argv[1]
SRC = sys.argv[2] if len(sys.argv) > 2 else "hyphen_icons_data.py"
open(os.path.join(D, "icons.py"), "w").write(open(SRC).read())

def edit(f, pairs):
    p = os.path.join(D, f); s = open(p).read()
    if "from icons import badge" in s:
        return
    s = s.replace("from issue_charts import chart", "from issue_charts import chart\nfrom icons import badge", 1)
    for a, b in pairs:
        if a not in s:
            print("WARNING: anchor not found in", f, ":", a[:60])
        s = s.replace(a, b, 1)
    open(p, "w").write(s)

edit("gen_pdf.py", [
    ("""<p class="hook" style="margin-top:16px;width:520px">{e(s['hook'])}</p></div>""",
     """<p class="hook" style="margin-top:16px;width:520px">{e(s['hook'])}</p><div class="bdg">{badge(s, 72)}</div></div>"""),
    ("""<div class="ybox" style="left:0;top:430px;width:640px;height:220px">""",
     """<div class="ybox" style="left:0;top:468px;width:640px;height:190px;padding-top:22px;padding-bottom:22px">"""),
    ("""  <p class="hook dk2">{e(s['hook'])}</p>""",
     """  <p class="hook dk2">{e(s['hook'])}</p>\n  <div class="bdg">{badge(s, 84)}</div>"""),
    ("""<div class="quote">{e(s['hook'])}</div>""",
     """<div class="quote">{e(s['hook'])}<div class="bdg">{badge(s, 64)}</div></div>"""),
    (".hook{{", ".bdg{{margin-top:16px;line-height:0;}}\n.bdg svg{{display:block;}}\n.hook{{"),
])
edit("gen_web.py", [
    ("""      <p class="hook">{e(s['hook'])}</p>""",
     """      <p class="hook">{e(s['hook'])}</p>\n      <div class="bdg">{badge(s, 96)}</div>"""),
    ("""<p class="quote">{e(s['hook'])}</p>""",
     """<p class="quote">{e(s['hook'])}</p><div class="bdg" style="margin-top:22px">{badge(s, 80)}</div>"""),
    (".hook{{", ".bdg{{line-height:0;margin:-22px 0 44px;}}\n.bdg svg{{display:block;}}\n@media (max-width:520px){{ .bdg svg{{width:76px;height:76px;}} }}\n.hook{{"),
])

# PDF: if a long headline pushes the icon into the yellow box below it, shrink that headline until it fits.
p = os.path.join(D, "pdf.js"); s = open(p).read()
FIT = """  // Keep each story icon clear of the box below it (shrink long headlines).
  await p.evaluate(() => {
    document.querySelectorAll('section.pg').forEach(pg => {
      const b = pg.querySelector('.bdg'), box = pg.querySelector('.ybox'), h = pg.querySelector('h2.stackh');
      if (!b || !box || !h) return;
      let fs = parseFloat(getComputedStyle(h).fontSize), n = 0;
      while (b.getBoundingClientRect().bottom > box.getBoundingClientRect().top - 12 && fs > 26 && n < 20) { fs -= 1.5; h.style.fontSize = fs + 'px'; n++; }
    });
  });
"""
if "Keep each story icon clear" not in s:
    s = s.replace("  // Replace CSS-gradient devices", FIT + "  // Replace CSS-gradient devices", 1)
    open(p, "w").write(s)
print("icons added")
