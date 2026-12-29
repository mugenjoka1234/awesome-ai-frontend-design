#!/usr/bin/env python3
"""Build screenshots/<concept>-<era>.png for all 45 stops, one canvas size.

Sources, in order of preference:
  - 1995/2000/2005 for dashboard/chat/product/mobile: screenshots-raw/
    (new predecessor renders, captured by shoot.js)
  - site, all nine stops: ../site-eras/screenshots/ (2008 stop not used)
  - 2011..directed for the other four: ../screenshots/ blind-ID PNGs,
    mapped back through ../screenshots/KEY.json (variant_index order:
    0=2011, 1=2015, 2=2021, 3=ai-default, 4=cream, 5=directed)

Normalization is fit-without-crop onto an 840x1120 (3:4) canvas with a
neutral letterbox: nothing is cut off, tall product renders scale down,
short dashboard renders centre vertically. Originals are never modified.
"""
import json, pathlib
from PIL import Image

HERE = pathlib.Path(__file__).parent
EXAMPLES = HERE.parent
W, H = 840, 1120
BG = (239, 237, 232)
ERAS = ["1995", "2000", "2005", "2011", "2015", "2021", "ai-default", "cream", "directed"]
CONCEPTS = ["site", "dashboard", "chat", "product", "mobile"]

SITE_FILES = {
    "1995": "site-1995-html.png", "2000": "site-2000-portal.png",
    "2005": "site-2005-web2.png", "2011": "site-2011-skeuo.png",
    "2015": "site-2015-flat.png", "2021": "site-2021-saas.png",
    "ai-default": "site-ai-default.png", "cream": "site-2026-cream.png",
    "directed": "site-directed.png",
}
VARIANT_ERAS = ["2011", "2015", "2021", "ai-default", "cream", "directed"]

def sources():
    src = {}
    for era, fn in SITE_FILES.items():
        src[("site", era)] = EXAMPLES / "site-eras" / "screenshots" / fn
    key = json.loads((EXAMPLES / "screenshots" / "KEY.json").read_text())
    for row in key:
        if row["sample"] in CONCEPTS:
            src[(row["sample"], VARIANT_ERAS[row["variant_index"]])] = (
                EXAMPLES / "screenshots" / (row["id"] + ".png"))
    for concept in ["dashboard", "chat", "product", "mobile"]:
        for era in ["1995", "2000", "2005"]:
            src[(concept, era)] = HERE / "screenshots-raw" / f"{concept}-{era}.png"
    return src

def main():
    src = sources()
    missing = [f"{c}-{e}" for c in CONCEPTS for e in ERAS
               if (c, e) not in src or not src[(c, e)].exists()]
    if missing:
        raise SystemExit("missing sources: " + ", ".join(missing))
    out = HERE / "screenshots"
    out.mkdir(exist_ok=True)
    for concept in CONCEPTS:
        for era in ERAS:
            im = Image.open(src[(concept, era)]).convert("RGB")
            scale = min(W / im.width, H / im.height)
            resized = im.resize((round(im.width * scale), round(im.height * scale)),
                                Image.LANCZOS)
            canvas = Image.new("RGB", (W, H), BG)
            canvas.paste(resized, ((W - resized.width) // 2, (H - resized.height) // 2))
            canvas.save(out / f"{concept}-{era}.png", optimize=True)
            print(f"{concept}-{era}.png  <- {src[(concept, era)].name} "
                  f"({im.width}x{im.height} -> {resized.width}x{resized.height} on {W}x{H})")
    print("done", len(CONCEPTS) * len(ERAS))

if __name__ == "__main__":
    main()
