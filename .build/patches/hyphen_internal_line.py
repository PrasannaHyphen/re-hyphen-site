# Weekly internal edition: Prasanna's standard confidentiality line (28 Oct 2026). Safe to run twice.
# Usage: python3 hyphen_internal_line.py <kit folder>      e.g. rehyphen
# Puts "Internal communications only. Not meant for external circulation." in the masthead,
# in the black band under it, and in the footer of the weekly internal email.
import sys, os
p = os.path.join(sys.argv[1], "gen.py")
s = open(p).read()
LINE = "Internal communications only. Not meant for external circulation."
if "Not meant for external circulation" in s:
    print("internal line already added"); sys.exit(0)
reps = [
    ("For Hyphen Brands team only. Do not forward to clients.", LINE),
    ("INTERNAL · Contains client-specific strategy. Do not forward outside Hyphen Brands.",
     "INTERNAL COMMUNICATIONS ONLY · Not meant for external circulation."),
    ("Questions or a story we missed: reply to this email.",
     LINE + "<br>Questions or a story we missed: reply to this email."),
]
done = 0
for a, b in reps:
    if a in s:
        s = s.replace(a, b, 1); done += 1
    else:
        print("WARNING: not found:", a[:60])
open(p, "w").write(s)
print(f"internal line added ({done}/3 places)")
