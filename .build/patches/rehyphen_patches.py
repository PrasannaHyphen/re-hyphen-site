# RE-HYPHEN kit patches requested by Prasanna on 28 Oct 2026. Run from the folder that contains rehyphen/,
# right after extracting the kit and before build.sh. Safe to run twice.
# 1) "Hyphen Brands" in the line under the masthead links to the home page.
# 2) "Brand strategy, design and communication" becomes "Brand strategy, design, digital and communication".
# 3) The weekly internal email footer gets the Hyphen contact line, in case it is forwarded to clients.
L = '<a href="https://www.hyphenbrands.com/" style="color:inherit;font-weight:700;text-decoration:underline;">Hyphen Brands</a>'
K = 'Real estate intelligence by'
A = 'Brand strategy, design and communication'
B = 'Brand strategy, design, digital and communication'
W = '<br>Questions or a story we missed: reply to this email.</td></tr>'
WN = ('<br>Questions or a story we missed: reply to this email.<br><span style="color:#fff;font-weight:700;">Hyphen Brands</span> · ' + B +
      ' · Mumbai · <a href="https://www.hyphenbrands.com/" style="color:#F5C518;">hyphenbrands.com</a> · '
      '<a href="mailto:newbiz@hyphenbrands.com" style="color:#F5C518;">newbiz@hyphenbrands.com</a></td></tr>')
P = {
    'gen.py': [(f"'{K} Hyphen Brands · Published every two months'", f"'{K} {L} · Published every two months'"),
               (f"<i>{K} Hyphen Brands ·", f"<i>{K} {L} ·"), (A, B)],
    'gen_web.py': [(f'<div class="meta">{K} Hyphen Brands ·', f'<div class="meta">{K} {L} ·')],
    'gen_pdf.py': [(f'<div class="cv-meta">{K} Hyphen Brands ·', f'<div class="cv-meta">{K} {L} ·'), (A, B)],
    'gen_archive.py': [(f'<div class="meta">{K} Hyphen Brands ·', f'<div class="meta">{K} {L} ·')],
}
for f, pairs in P.items():
    p = 'rehyphen/' + f; s = open(p).read()
    for a, b in pairs:
        s = s.replace(a, b)
    if f == 'gen.py' and 'newbiz@hyphenbrands.com" style="color:#F5C518;"' not in s:
        s = s.replace(W, WN, 1)
    open(p, 'w').write(s)
print('RE-HYPHEN patches applied')
