# Turns a patched RE-HYPHEN kit folder into the Between the Lines kit, in place. Safe to run twice.
# Usage: python3 hyphen_btl.py <kit folder>      e.g. rehyphen
# Run it LAST, after rehyphen_patches, morse, help, icons, unsub ("Between the Lines"), tracking (between-the-lines)
# and storylinks, so their anchors still match. Between the Lines is Hyphen Brands' quarterly
# sector-intelligence newsletter for non-real-estate clients and prospects; it shares RE-HYPHEN's design.
import sys, os, re
D = sys.argv[1]
FILES = ["gen.py", "gen_pdf.py", "gen_web.py", "gen_archive.py", "build.sh", "pdf.js", "inject.py", "minify.py"]

# order matters: specific phrases first, generic names last
REPL = [
    # wordmarks
    ('RE-<br>HY<br>PHEN', 'BETWEEN<br>THE<br>LINES'),
    ('RE-<br>HYPHEN', 'BETWEEN<br>THE LINES'),
    ('<span>RE-</span>HYPHEN', '<span>BETWEEN</span> THE LINES'),
    # taglines
    ('The hyphen between news<br>and what it means.', 'Reading between the lines<br>of the news, sector by sector.'),
    ('The hyphen between news and what it means.', 'Reading between the lines of the news, sector by sector.'),
    # descriptors and cadence
    ('Weekly real estate intelligence', 'Weekly sector intelligence'),
    ('Real estate intelligence by Hyphen Brands', 'Sector intelligence by Hyphen Brands'),
    ('real estate intelligence', 'sector intelligence'),
    ('Real estate intelligence', 'Sector intelligence'),
    ('Published every two months', 'Published every quarter'),
    ('arrives every two months', 'arrives every quarter'),
    ('in your inbox every two months', 'in your inbox every quarter'),
    ('nine shifts that defined Indian real estate in', 'the shifts across Indian business in'),
    ('Nine shifts that defined Indian real estate in', 'The shifts across Indian business in'),
    ('for developers and buyers.', 'for brands and the businesses behind them.'),
    ('for your next launch?', 'for your brand?'),
    # hard-coded RE-HYPHEN issue text in the kit
    ('Rates turned, supply surged, and Navi Mumbai got its airlines. Nine shifts, and what they mean.', '{BM.get(\'preheader\', BM[\'editorial\'][:110])}'),
    ('<h5>Nine shifts in this issue</h5>', '<h5>{len(BM[\'shifts\'])} shifts in this issue</h5>'),
    ('What we’re watching in November–December', 'What we’re watching next quarter'),
    ('What we’re watching<br>in November–December', 'What we’re watching<br>next quarter'),
    ('"datePublished":"2026-10-26"', '"datePublished":"{BM.get(\'published\', \'\')}"'),
    # file names, paths, campaign
    ('RE-HYPHEN_website_upload.zip', 'Between-the-Lines_website_upload.zip'),
    ('RE-HYPHEN_', 'Between-the-Lines_'),
    ('Subscribe%20to%20RE-HYPHEN', 'Subscribe%20to%20Between%20the%20Lines'),
    ('RE-HYPHEN%20conversation', 'Between%20the%20Lines%20conversation'),
    ('re-hyphen', 'between-the-lines'),
    ('RE-HYPHEN', 'Between the Lines'),
]

changed = 0
for f in FILES:
    p = os.path.join(D, f)
    if not os.path.exists(p):
        continue
    s = o = open(p, encoding="utf-8").read()
    for a, b in REPL:
        s = s.replace(a, b)
    if s != o:
        open(p, "w", encoding="utf-8").write(s)
        changed += 1

# size the longer wordmark so it fits where "RE- / HYPHEN" did
def sub(f, a, b):
    p = os.path.join(D, f)
    s = open(p, encoding="utf-8").read()
    if a in s:
        open(p, "w", encoding="utf-8").write(s.replace(a, b))

sub("gen.py", "font-size:56px;letter-spacing:-2px;color:{K};line-height:.88;\">BETWEEN", "font-size:40px;letter-spacing:-1.5px;color:{K};line-height:.9;\">BETWEEN")
sub("gen_pdf.py", ".stack{{font-weight:900;font-size:138px;", ".stack{{font-weight:900;font-size:104px;")
sub("gen_pdf.py", 'top:70px;font-size:120px;margin:0">BETWEEN', 'top:70px;font-size:96px;margin:0">BETWEEN')
sub("gen_web.py", ".stack{{font-weight:900;font-size:clamp(84px,11vw,150px);", ".stack{{font-weight:900;font-size:clamp(60px,8.5vw,118px);")
sub("gen_archive.py", ".stack{{font-weight:900;font-size:clamp(70px,10vw,140px);", ".stack{{font-weight:900;font-size:clamp(54px,8vw,112px);")

left = 0
for f in FILES:
    p = os.path.join(D, f)
    if os.path.exists(p):
        left += len(re.findall(r"RE-HYPHEN|re-hyphen", open(p, encoding="utf-8").read()))
print(f"Between the Lines kit ready ({changed} files changed; RE-HYPHEN mentions left: {left})")
