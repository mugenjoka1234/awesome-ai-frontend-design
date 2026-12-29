#!/usr/bin/env python3
"""Produce embeddable variants of the explore gallery.

  python3 make-embed.py --base64   -> embed-base64.html
      Single self-contained fragment: every screenshot inlined as a
      base64 data URI (PNG re-encoded as 700px JPEG q80 first, so the file
      stays article-preview sized). No external assets at all.
  python3 make-embed.py --jpg [dir] -> <dir>/*.jpg + embed-jpg.html
      Asset JPGs (default dir: site-assets/) plus a fragment whose
      data-base points at that folder, for a site page that serves
      images as files. Edit data-base in the fragment to the URL path
      the assets are deployed under.

Both start from embed.html (regenerate it with generate.py first).
The gallery JS builds image URLs as data-base + <concept>-<era>.png;
for these variants a small override map rewrites each URL.
"""
import base64, io, pathlib, sys
from PIL import Image

HERE = pathlib.Path(__file__).parent
CONCEPTS = ["site", "dashboard", "chat", "product", "mobile"]
ERAS = ["1995", "2000", "2005", "2011", "2015", "2021", "ai-default", "cream", "directed"]

def jpeg_bytes(png_path, quality=82, width=None):
    buf = io.BytesIO()
    im = Image.open(png_path).convert("RGB")
    if width and im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(buf, "JPEG", quality=quality, optimize=True)
    return buf.getvalue()

def with_override(fragment, mapping_js):
    """Inject a URL-rewrite map the gallery JS consults via window.__xgSrc."""
    hook = ("<script>window.__xgSrc=function(u){var m=" + mapping_js +
            ";for(var k in m){if(u.slice(-k.length)===k)return m[k];}return u;};</script>\n")
    return fragment.replace('<div class="xg"', hook + '<div class="xg"', 1)

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--base64"
    fragment = (HERE / "embed.html").read_text()
    if mode == "--base64":
        mapping = {}
        for c in CONCEPTS:
            for e in ERAS:
                data = jpeg_bytes(HERE / "screenshots" / f"{c}-{e}.png", quality=80, width=700)
                mapping[f"{c}-{e}.png"] = "data:image/jpeg;base64," + base64.b64encode(data).decode()
        import json
        out = HERE / "embed-base64.html"
        out.write_text(with_override(fragment, json.dumps(mapping)))
        print(out.name, f"{out.stat().st_size/1024:.0f} KB, {len(mapping)} images inlined")
    elif mode == "--jpg":
        dest = HERE / (sys.argv[2] if len(sys.argv) > 2 else "site-assets")
        dest.mkdir(parents=True, exist_ok=True)
        mapping = {}
        total = 0
        for c in CONCEPTS:
            for e in ERAS:
                data = jpeg_bytes(HERE / "screenshots" / f"{c}-{e}.png")
                (dest / f"{c}-{e}.jpg").write_bytes(data)
                mapping[f"{c}-{e}.png"] = f"{dest.name}/{c}-{e}.jpg"
                total += len(data)
        import json
        out = HERE / "embed-jpg.html"
        out.write_text(with_override(fragment, json.dumps(mapping)))
        print(f"{len(mapping)} JPGs in {dest.name}/ ({total/1024:.0f} KB total) + {out.name}")
    else:
        raise SystemExit(__doc__)

if __name__ == "__main__":
    main()
