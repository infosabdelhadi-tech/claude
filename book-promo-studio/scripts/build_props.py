#!/usr/bin/env python3
"""Build Remotion props for one video variant.
  build_props.py <book> <variant-id> <passage-id> <words.json> <audio.mp3> --hook-end S --reveal S --tail S --hook-img rel/path
Cleans word tokens (merges « » ? , into neighbours) and keeps exact passage + rects from passages.json."""
import json, sys, subprocess, argparse, pathlib
ap = argparse.ArgumentParser()
ap.add_argument("book"); ap.add_argument("vid"); ap.add_argument("passage"); ap.add_argument("words"); ap.add_argument("audio")
ap.add_argument("--hook-end", type=float, required=True); ap.add_argument("--reveal", type=float, required=True)
ap.add_argument("--tail", type=float, default=3.4); ap.add_argument("--hook-img"); ap.add_argument("--message", default="80 lettres d’un chien à celui qui l’a aimé")
ap.add_argument("--hl-start", type=float); ap.add_argument("--hl-end", type=float); ap.add_argument("--cta", default="Découvre le livre sur Amazon"); ap.add_argument("--variant", default="A")
a = ap.parse_args()
R = pathlib.Path(__file__).resolve().parent.parent; B = R/"books"/a.book
raw = json.load(open(a.words)); words = []; pend = ""
for w in raw:
    t = w["text"]
    if t == "«": pend = "« "; continue
    if t in ("?", "»", "»,", "!", ",", ":") and words: words[-1]["text"] += (" " if t.startswith("»") else "") + t; words[-1]["end"] = w["end"]; continue
    words.append(dict(text=pend + t, start=w["start"], end=w["end"])); pend = ""
p = next(x for x in json.load(open(B/"scripts"/"passages.json")) if x["id"] == a.passage)
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",B/"audio"/a.audio]))
props = dict(variant=a.variant, durationSec=round(max(a.reveal + 6, dur + a.tail), 2), hookEnd=a.hook_end, revealStart=a.reveal,
  hook=dict(lines=[], background=a.hook_img),
  reading=[dict(page=f"books/{a.book}/pages/page-{p['page']:03d}.png", rects=p["rects"], passage=p["passage"], start=a.hl_start if a.hl_start is not None else a.hook_end+0.2, end=a.hl_end if a.hl_end is not None else a.reveal-0.2)],
  reveal=dict(cover=f"books/{a.book}/assets/cover-front.jpg", message=a.message, cta=a.cta),
  words=words, audio=f"books/{a.book}/audio/{a.audio}")
out = B/"scripts"/f"{a.vid}.props.json"; json.dump(props, open(out, "w"), ensure_ascii=False, indent=1); print(out, props["durationSec"], "s")
