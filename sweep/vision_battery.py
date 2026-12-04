#!/usr/bin/env python3
"""Threaded OpenRouter vision battery — Pho Mai Mai new-site sign-off (clone of lumpia-rva pattern)."""
import base64, glob, json, os, re, urllib.request
from concurrent.futures import ThreadPoolExecutor

ENV = os.path.expanduser("~/.hermes/.env")
KEY = None
for line in open(ENV):
    if line.startswith("OPENROUTER_API_KEY="):
        KEY = line.split("=", 1)[1].strip().strip('"').strip("'")
if not KEY:
    raise SystemExit("OPENROUTER_API_KEY not found")

HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = sorted(glob.glob(os.path.join(HERE, "v_*.png")))

Q = """This is a full-page {tag} screenshot of a small wine & spirits store website (GPT Wine & Spirits, Cockeysville MD, pre-opening teaser), width {w}px.
List every real visual or layout defect: misaligned columns/grids, text overflowing or clipped, overlapping elements, uneven spacing, stretched or distorted images, broken nav/footer, garbled characters, empty gaps that look unfinished.
Intentional design you must NOT flag: the deep navy/dark palette, diagonal pinstripe texture in the dark hero band, decorative color fields, champagne-gold accent rules, diamond bullet shapes, normal responsive line-wrapping, footer text wrapping, 1-2px nits, a Google map embed whose tiles are blank or show a consent wall (proven headless-capture artifact).
End your answer with exactly one line: VERDICT: CLEAN | MAP-BLANK | DEFECTS
"""

def call(path):
    name = os.path.basename(path)
    b64 = base64.b64encode(open(path, "rb").read()).decode()
    tag = "desktop (1280px viewport)" if "desktop" in name or name == "v_99_og.png" else "mobile (390px viewport)"
    w = "1280" if "desktop" in name else "390"
    prompt = Q.format(tag=tag, w=w)
    if name == "v_99_og.png":
        prompt = ("This is a 1200x630 social share card (og image) for a wine & spirits store. "
                  "Check: any text clipped or overlapping, text running past the canvas, distorted imagery, "
                  "garbled characters (mojibake instead of Vietnamese diacritics), or builder/preview wording. "
                  "End with exactly one line: VERDICT: CLEAN | DEFECTS")
    body = json.dumps({
        "model": "google/gemini-3-flash-preview",
        "max_tokens": 600,
        "temperature": 0,
        "messages": [{"role": "user", "content": [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": "data:image/png;base64," + b64}},
        ]}],
    }).encode()
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=body, headers={
        "Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                j = json.load(r)
            txt = j["choices"][0]["message"]["content"].strip()
            m = re.search(r"VERDICT:\s*(CLEAN|MAP-BLANK|DEFECTS)", txt)
            return name, (m.group(1) if m else "UNPARSED"), txt
        except Exception as e:
            if attempt == 2:
                return name, "ERROR", str(e)

results = {}
with ThreadPoolExecutor(max_workers=5) as ex:
    for name, verdict, txt in ex.map(call, SHOTS):
        results[name] = {"verdict": verdict, "text": txt}
        print(name, "->", verdict)
json.dump(results, open(os.path.join(HERE, "vision-results.json"), "w"), indent=1)
bad = {n: r["text"] for n, r in results.items() if r["verdict"] not in ("CLEAN",)}
print("==== non-CLEAN details ====")
for n, t in bad.items():
    print("----", n, results[n]["verdict"]); print(t[:700])
