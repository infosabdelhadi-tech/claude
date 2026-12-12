#!/usr/bin/env python3
"""QC: qc.py <book> <variant>  — checks props + final MP4. Exit 1 on any failure."""
import sys, json, subprocess, hashlib, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent; book, vid = sys.argv[1:3]; B = R/"books"/book
props = json.load(open(B/"scripts"/f"{vid}.props.json")); mp4 = B/"renders"/f"{vid}.mp4"
res = []
def chk(name, ok, info=""): res.append(ok); print(("PASS" if ok else "FAIL"), name, info)
# cover is the original file
chk("cover is original file", hashlib.sha256((R/"public"/props["reveal"]["cover"]).read_bytes()).hexdigest() == hashlib.sha256((B/"assets"/"cover-front.jpg").read_bytes()).hexdigest() and (B/"assets"/"cover-front.jpg").read_bytes() == pathlib.Path(R/"../book/video/promo/assets/book-front.jpg").read_bytes(), "matches book/video/promo/assets/book-front.jpg")
# highlighted passages exist exactly once in the PDF, on the stated page
for h in props["reading"]:
    r = subprocess.run(["python3", str(R/"scripts"/"pdf_extract.py"), book, "find", h["passage"]], capture_output=True, text=True)
    pg = int(re.search(r"page-(\d+)", h["page"]).group(1)); j = json.loads(r.stdout) if r.returncode == 0 else {}
    chk("passage matches PDF", r.returncode == 0 and j["page"] == pg and j["rects"] == h["rects"], f"page {pg}")
# narration says the passage verbatim
spoken = " ".join(w["text"] for w in props["words"]).replace("«", "").replace("»", "")
norm = lambda s: re.sub(r"[\s’']+", " ", s.replace("’", "'")).strip().lower()
chk("narration contains passage verbatim", all(norm(h["passage"]) in norm(spoken) for h in props["reading"]))
# video specs
v = json.loads(subprocess.check_output(["ffprobe","-v","error","-print_format","json","-show_streams","-show_format",mp4]))
vs = next(s for s in v["streams"] if s["codec_type"]=="video"); au = next((s for s in v["streams"] if s["codec_type"]=="audio"), None)
chk("1080x1920", (vs["width"], vs["height"]) == (1080, 1920)); chk("30 fps", vs["r_frame_rate"] == "30/1"); chk("h264 + aac", vs["codec_name"]=="h264" and au and au["codec_name"]=="aac")
d = float(v["format"]["duration"]); chk("duration 15-30 s", 15 <= d <= 30, f"{d:.2f}s")
chk("audio/video length match", au and abs(float(au["duration"]) - float(vs["duration"])) < 0.15)
# loudness
o = subprocess.run(["ffmpeg","-hide_banner","-i",mp4,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]); P = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", o)[-1])
chk("loudness -16..-12 LUFS", -16 <= I <= -12, f"{I} LUFS"); chk("true peak <= -1 dBFS", P <= -1, f"{P} dBFS")
# subtitle sync: every word inside audio duration, ordered
w = props["words"]; chk("subtitle timings ordered and within audio", all(a["start"] <= a["end"] <= b["start"] + 0.01 for a, b in zip(w, w[1:])) and w[-1]["end"] <= float(au["duration"]) + 0.05)
sys.exit(0 if all(res) else 1)
