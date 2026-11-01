# Makes a newsletter email keep its colours when saved as a Gmail draft through the API. Safe to run twice.
# Usage: python3 hyphen_gmailsafe.py <in.html> <out.html>
# Why: Gmail's draft API strips <style> blocks, class names and the CSS "background:" shorthand, so the
# yellow masthead and black bands turn white. This copies every class rule into the element's own style,
# rewrites "background:<colour>" as "background-color:<colour>" and adds the old bgcolor attribute too.
import sys, re
src, dst = sys.argv[1], sys.argv[2]
h = open(src, encoding="utf-8").read()

# 1) class rules from <style> blocks (ignore @media; those can't survive anyway)
css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", h, re.S))
css_no_media = re.sub(r"@media[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", "", css)
rules = {}
for sel, body in re.findall(r"\.([A-Za-z0-9_-]+)\s*\{([^}]*)\}", css_no_media):
    rules[sel] = rules.get(sel, "") + body.strip().rstrip(";") + ";"

def fix_bg(style):
    style = re.sub(r"background\s*:\s*(#[0-9A-Fa-f]{3,8}|[a-zA-Z]+)\s*(;|$)", r"background-color:\1\2", style)
    return style

def tag_fix(m):
    tag = m.group(0)
    name = m.group(1).lower()
    cls = re.search(r'\sclass="([^"]*)"', tag)
    sty = re.search(r'\sstyle="([^"]*)"', tag)
    add = ""
    if cls:
        add = "".join(rules.get(c, "") for c in cls.group(1).split())
        tag = tag.replace(cls.group(0), "")
    style = add + (sty.group(1) if sty else "")
    style = fix_bg(style).strip()
    if sty:
        tag = tag.replace(sty.group(0), "")
    if style:
        tag = re.sub(r"(/?>)$", ' style="' + style.replace('"', "'") + r'"\1', tag, count=1)
        bg = re.search(r"background-color:\s*(#[0-9A-Fa-f]{3,8})", style)
        if bg and name in ("td", "table", "tr") and "bgcolor=" not in tag:
            tag = re.sub(r"^<(\w+)", lambda x: "<" + x.group(1) + ' bgcolor="' + bg.group(1) + '"', tag, count=1)
    return tag

h = re.sub(r"<([a-zA-Z][a-zA-Z0-9]*)\b[^<>]*?(?:class|style)=\"[^<>]*?>", tag_fix, h)
# body background lives on <body>, which Gmail drops: the outer table already carries it
open(dst, "w", encoding="utf-8").write(h)
left = len(re.findall(r'\sclass="', h)) , len(re.findall(r"background\s*:", h))
print(f"gmail-safe: {dst} ({len(h)//1024} KB; classes left {left[0]}, background shorthands left {left[1]})")
