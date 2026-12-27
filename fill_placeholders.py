"""Optional last tweaks before upload. Fill in only what you need, then run:  python3 fill_placeholders.py
Your WhatsApp number (+92 309 052 63 78) and email (Dezynors@gmail.com) are already set on every page.
"""
import os, re

ABOUT_STORY = ""   # 2-4 sentences: who you are and why you started Dezynor (replaces the placeholder on the About page)
DOMAIN      = ""   # only if your site address is NOT https://www.dezynor.com, e.g. https://growth.dezynor.com

story = re.compile(r"\[Add your real story here[^\]]*\]")
n = 0
for root, _, files in os.walk("."):
    for f in files:
        if not f.endswith((".html", ".xml", ".txt")):
            continue
        p = os.path.join(root, f)
        t = open(p, encoding="utf-8").read(); o = t
        if ABOUT_STORY: t = story.sub(ABOUT_STORY, t)
        if DOMAIN: t = t.replace("https://www.dezynor.com", DOMAIN.rstrip("/"))
        if t != o:
            open(p, "w", encoding="utf-8").write(t); n += 1
print("Updated", n, "files")
