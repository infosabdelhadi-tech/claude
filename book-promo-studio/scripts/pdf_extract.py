#!/usr/bin/env python3
"""Extract text + word boxes from a book's interior PDF, render chosen pages, and
locate exact passages (for highlights).  Usage:
  pdf_extract.py <book-slug> index                 -> pages/text.json (all pages, words+bboxes)
  pdf_extract.py <book-slug> render 12 13 [--zoom 3] -> pages/page-012.png ...
  pdf_extract.py <book-slug> find "exact passage"  -> page + rects (normalised 0..1); fails if not found
"""
import sys, json, re, pathlib, unicodedata
import pymupdf

ROOT = pathlib.Path(__file__).resolve().parent.parent / "books"

def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("­", "").replace("‐", "-").replace("‑", "-")
    s = s.replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", s).strip().lower()

def load(slug):
    return pymupdf.open(ROOT / slug / "assets" / "interior.pdf")

def page_words(page):
    W, H = page.rect.width, page.rect.height
    return [dict(t=w[4], x0=w[0]/W, y0=w[1]/H, x1=w[2]/W, y1=w[3]/H) for w in page.get_text("words")]

def find(doc, passage):
    # Words are matched in reading order; hyphenated line-breaks ("l'in‐ / connu") are rejoined.
    target = norm(passage).replace("-", "")
    hits = []
    for pno, page in enumerate(doc, 1):
        ws = page_words(page)
        toks = [norm(w["t"]).replace("-", "") for w in ws]
        for i in range(len(ws)):
            acc = ""
            for j in range(i, min(i + 80, len(ws))):
                acc = (acc + " " + toks[j]).strip() if not (j > i and ws[j-1]["t"][-1:] in "-‐") else acc + toks[j]
                if acc == target:
                    hits.append(dict(page=pno, words=ws[i:j+1])); break
                if not target.startswith(acc): break
    return hits

def lines(words):
    """merge word boxes into per-line rects"""
    out = []
    for w in words:
        if out and abs(out[-1]["y0"] - w["y0"]) < 0.01:
            r = out[-1]; r["x1"] = max(r["x1"], w["x1"]); r["x0"] = min(r["x0"], w["x0"])
            r["y1"] = max(r["y1"], w["y1"])
        else:
            out.append(dict(x0=w["x0"], y0=w["y0"], x1=w["x1"], y1=w["y1"]))
    return out

if __name__ == "__main__":
    slug, cmd, *rest = sys.argv[1:]
    doc = load(slug); pages = ROOT / slug / "pages"; pages.mkdir(exist_ok=True)
    if cmd == "index":
        data = [dict(page=i+1, text=p.get_text(), words=page_words(p)) for i, p in enumerate(doc)]
        (pages / "text.json").write_text(json.dumps(data, ensure_ascii=False))
        print(f"indexed {len(data)} pages")
    elif cmd == "render":
        zoom = 3.0
        if "--zoom" in rest: k = rest.index("--zoom"); zoom = float(rest[k+1]); del rest[k:k+2]
        for n in map(int, rest):
            doc[n-1].get_pixmap(matrix=pymupdf.Matrix(zoom, zoom)).save(pages / f"page-{n:03d}.png")
            print("rendered", n)
    elif cmd == "find":
        h = find(doc, " ".join(rest))
        if len(h) != 1: sys.exit(f"ERROR: passage matched {len(h)} times (need exactly 1)")
        print(json.dumps(dict(page=h[0]["page"], rects=lines(h[0]["words"])), indent=1))
