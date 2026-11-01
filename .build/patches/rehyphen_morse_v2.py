# Turns the dash-dot rule into Morse code for "HYPHEN" (.... -.-- .--. .... . -.) in every output.
import sys
D = sys.argv[1]
DOT, DASH, GAP, LGAP, WGAP = 4, 14, 4, 10, 22
CODE = {'H': '....', 'Y': '-.--', 'P': '.--.', 'E': '.', 'N': '-.'}
seq = []  # (is_mark, length)
for li, ch in enumerate('HYPHEN'):
    for ei, sym in enumerate(CODE[ch]):
        seq.append((True, DOT if sym == '.' else DASH))
        if ei < len(CODE[ch]) - 1: seq.append((False, GAP))
    seq.append((False, LGAP if li < 5 else WGAP))
CYCLE = sum(l for _, l in seq)
stops, x = [], 0
for on, l in seq:
    c = '{K}' if on else 'transparent'
    stops.append(f"{c} {x}px {x + l}px"); x += l
G = ",".join(stops)
DD = f'DD = f"linear-gradient(90deg,{G}) 0 0/{CYCLE}px 100% no-repeat"'
VDD = f'VDD = f"linear-gradient(180deg,{G}) 0 0/100% {CYCLE}px no-repeat"'
OLD_DD = 'DD = f"repeating-linear-gradient(90deg,{K} 0 26px,transparent 26px 34px,{K} 34px 40px,transparent 40px 48px)"'
OLD_VDD = 'VDD = f"repeating-linear-gradient(180deg,{K} 0 26px,transparent 26px 34px,{K} 34px 40px,transparent 40px 48px)"'
import re
for f in ('gen_web.py', 'gen_pdf.py'):
    p = f"{D}/{f}"; s = open(p).read()
    s = re.sub(r'^DD = f".*"$', lambda m: DD, s, flags=re.M)
    s = re.sub(r'^VDD = f".*"$', lambda m: VDD, s, flags=re.M)
    # every horizontal rule at least one full word wide
    s = re.sub(r'(class="dd"[^>]*?width:)(200|220|280|300)px', r'\g<1>240px', s)
    s = s.replace('.dd" style="width:280px"', '.dd" style="width:240px"')
    s = re.sub(r'(<div class="dd" style="width:)(280|300)px', r'\g<1>240px', s)
    s = s.replace('.head .dd{{width:220px;}}', '.head .dd{{width:240px;}}')
    open(p, 'w').write(s)
# email: table cells, one HYPHEN
cells = "".join((f'<td width="{l}" height="5" style="background:{{color}};font-size:0;line-height:0;">&nbsp;</td>' if on else
                 f'<td width="{l}" style="font-size:0;line-height:0;">&nbsp;</td>') for on, l in seq[:-1])
p = f"{D}/gen.py"; s = open(p).read()
a = s.index('def dashdot('); b = s.index('def masthead(')
s = s[:a] + ('def dashdot(color=K, n=1):\n    """Morse code for HYPHEN: .... -.-- .--. .... . -."""\n'
             f"    cells = f'{cells}'\n"
             "    return f'<table role=\"presentation\" cellpadding=\"0\" cellspacing=\"0\"><tr>{cells}</tr></table>'\n\n\n") + s[b:]
open(p, 'w').write(s)
# chart timeline line
p = f"{D}/charts.py"; s = open(p).read()
s = re.sub(r'stroke-dasharray="[0-9 ]+"', 'stroke-dasharray="' + " ".join(str(l) for _, l in seq[:-1]) + ' 10 100000"', s); open(p, 'w').write(s)
print('morse HYPHEN applied, cycle', CYCLE)
# PDF: pdf.js redraws .dd/.vdd as vector SVG; make it draw the same Morse sequence.
p = f"{D}/pdf.js"; s = open(p).read()
SEQJS = "[" + ",".join(f"[{1 if on else 0},{l}]" for on, l in seq) + "]"
H_OLD = "if (el.classList.contains('dd')) { for (let x = 0; x < w; x += 48) { rect(s, x, 0, Math.min(26, w - x), h); if (x + 34 < w) rect(s, x + 34, 0, Math.min(6, w - x - 34), h); } }"
V_OLD = "else if (el.classList.contains('vdd')) { for (let y = 0; y < h; y += 48) { rect(s, 0, y, w, Math.min(26, h - y)); if (y + 34 < h) rect(s, 0, y + 34, w, Math.min(6, h - y - 34)); } }"
H_NEW = f"if (el.classList.contains('dd')) {{ const M = {SEQJS}; let x = 0; for (const [on, l] of M) {{ if (x >= w) break; if (on) rect(s, x, 0, Math.min(l, w - x), h); x += l; }} }}"
V_NEW = f"else if (el.classList.contains('vdd')) {{ const M = {SEQJS}; let y = 0; for (const [on, l] of M) {{ if (y >= h) break; if (on) rect(s, 0, y, w, Math.min(l, h - y)); y += l; }} }}"
s = s.replace("let x = 0; while (x < w) { for (const [on, l] of M) { if (x >= w) break; if (on) rect(s, x, 0, Math.min(l, w - x), h); x += l; } }", "let x = 0; for (const [on, l] of M) { if (x >= w) break; if (on) rect(s, x, 0, Math.min(l, w - x), h); x += l; }")
s = s.replace("let y = 0; while (y < h) { for (const [on, l] of M) { if (y >= h) break; if (on) rect(s, 0, y, w, Math.min(l, h - y)); y += l; } }", "let y = 0; for (const [on, l] of M) { if (y >= h) break; if (on) rect(s, 0, y, w, Math.min(l, h - y)); y += l; }")
if H_OLD in s: s = s.replace(H_OLD, H_NEW)
if V_OLD in s: s = s.replace(V_OLD, V_NEW)
s = re.sub(r"const M = \[\[.*?\]\];", "const M = " + SEQJS + ";", s)
open(p, 'w').write(s)
print('pdf.js morse ok', "const M =" in s)
