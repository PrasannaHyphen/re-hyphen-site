# Adds "Where Hyphen can help" + "Write to us at newbiz@hyphenbrands.com" (email link) to each RE-HYPHEN shift,
# on the web page and in the PDF. Shown only for shifts that have a 'help' field in BIMONTHLY (content.py).
# Run from the folder that contains rehyphen/, after extracting the kit and before build.sh. Safe to run twice.
import re
TAG = "RE-HYPHEN"
MAIL = ("{('<p class=\"mailus\">Write to us at <a href=\"mailto:newbiz@hyphenbrands.com?subject=' + quote('" + TAG +
        ": ' + s['tag']) + '\">newbiz@hyphenbrands.com</a></p>') if s.get('help') else ''}")
HW = "{('<div class=\"help\"><h3>Where Hyphen can help</h3><p>' + e(s['help']) + '</p>') if s.get('help') else ''}" + MAIL + "{'</div>' if s.get('help') else ''}"
HP = "{('<h3 style=\"margin-top:12px\">Where Hyphen can help</h3><p class=\"body\">' + e(s['help']) + '</p>') if s.get('help') else ''}" + MAIL
HK = "{('<h3 class=\"ink\" style=\"margin-top:14px\">Where Hyphen can help</h3><p class=\"ink\">' + e(s['help']) + '</p>') if s.get('help') else ''}" + MAIL

def addq(s):
    return s if 'from urllib.parse import quote' in s else 'from urllib.parse import quote\n' + s

p = 'rehyphen/gen_web.py'; s = open(p).read()
if 'Where Hyphen can help' not in s:
    a = """      <div class="means"><h3>What it means</h3><p>{e(s['means'])}</p></div>"""
    s = s.replace(a, a + "\n      " + HW, 1)
    a = """<h3>What it means</h3><p class="strong">{e(s['means'])}</p>"""
    s = s.replace(a, a + HW.replace('class=\\"help\\"', 'class=\\"help hy\\"'), 1)
    s = s.replace(".chart svg{{max-height:240px;}}", ".chart svg{{max-height:240px;}}\n.help{{margin-top:34px;border-top:6px solid var(--k);padding-top:18px;}}\n.help p{{margin:0;font-size:16px;line-height:1.7;}}\n.help .mailus{{margin-top:12px;font-size:14px;font-weight:700;}}\n.help .mailus a{{color:var(--k);background:var(--y);padding:2px 6px;text-decoration:none;}}\n.yel .help .mailus a{{background:var(--k);color:var(--y);}}", 1)
    s = addq(s); open(p, 'w').write(s)
p = 'rehyphen/gen_pdf.py'; s = open(p).read()
if 'Where Hyphen can help' not in s:
    a = """  <h3>What happened</h3><p class="body">{e(s['happened'])}</p></div>
<div class="hatch\""""
    s = s.replace(a, a.replace("</p></div>", "</p>\n  " + HP + "</div>"), 1)
    a = """  <div class="kbox"><h3 class="y">What it means</h3><p>{e(s['means'])}</p></div></div>"""
    s = s.replace(a, a[:-6] + "\n  " + HP + "</div>", 1)
    a = """<h3 class="ink" style="margin-top:18px">What it means</h3><p class="ink">{e(s['means'])}</p>"""
    s = s.replace(a, a + HK, 1)
    s = s.replace(".chart svg{{max-height:210px;}}", ".chart svg{{max-height:150px;}}", 1)
    s = s.replace(".body{{font-size:14.5px;line-height:1.6;", ".body{{font-size:13.5px;line-height:1.55;", 1)
    s = s.replace(".blk p{{font-size:15px;", ".blk p{{font-size:13.5px;", 1).replace(".dem{{margin:0;padding-left:18px;font-size:15px;", ".dem{{margin:0;padding-left:18px;font-size:13.5px;", 1)
    s = s.replace(".kbox{{", ".mailus{{font-size:12.5px;font-weight:700;margin:4px 0 0;}}\n.mailus a{{color:{K};background:{Y};padding:1px 5px;text-decoration:none;}}\n.ybg .mailus a{{background:{K};color:{Y};}}\n.kbox{{", 1)
    s = addq(s); open(p, 'w').write(s)
print('help section patch applied')
