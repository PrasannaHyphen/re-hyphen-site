# Replaces the client-email footer line with a clear unsubscribe notice and a one-click unsubscribe email link.
# Usage: python3 hyphen_unsub.py <kit folder> "<Newsletter name>"   e.g. rehyphen "RE-HYPHEN"   (before build.sh; safe to run twice)
import sys, os, re
from urllib.parse import quote
D, NAME = sys.argv[1], sys.argv[2]
p = os.path.join(D, "gen.py"); s = open(p).read()
if "one-click unsubscribe" not in s:
    link = "mailto:newbiz@hyphenbrands.com?subject=" + quote("Unsubscribe " + NAME) + "&body=" + quote("Please remove me from " + NAME + ".")
    new = ("<!-- one-click unsubscribe -->You’re receiving " + NAME + " because you have worked with, or been in touch with, Hyphen Brands. "
           "You can unsubscribe at any time: <a href=\"" + link + "\" style=\"color:#fff;font-weight:700;\">unsubscribe here</a>, "
           "or simply reply with the word ‘unsubscribe’. We will remove you from our mailing list within one working day.")
    s2 = re.sub(r"You’re receiving this because you work with Hyphen Brands\. To stop receiving [^<]*?, reply with ‘unsubscribe’\.", lambda m: new, s, count=1)
    if s2 == s:
        print("WARNING: footer line not found in gen.py")
    open(p, "w").write(s2)
print("unsubscribe line added")
