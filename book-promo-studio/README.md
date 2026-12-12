# Book Promo Studio (work in progress)

Remotion + Python tooling for 9:16 book promo videos.

Setup: `cd book-promo-studio && npm install && pip install pymupdf`
Render env (sandbox): `export REMOTION_BROWSER=<path to chrome-headless-shell>` and pass `--chrome-mode=headless-shell`.

- `python3 scripts/pdf_extract.py <book> index|render <pages>|find "<exact passage>"` — real pages and exact highlight rectangles; `find` fails if the text isn't in the PDF.
- `src/templates/PromoVideo.tsx` — props-driven composition (Hook, PageReading, ProductReveal, Subtitles).
- Status: Phases 2-3 partly done; ElevenLabs, script generation, variants A-E and QC not built yet.
