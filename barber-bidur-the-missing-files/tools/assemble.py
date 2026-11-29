#!/usr/bin/env python3
"""Assemble the final 1080x1920 trailer from generated assets, driven by prompts/shots.json.

Expected assets (any missing one falls back to its animatic slate / silence, so the
edit can be checked at every stage of production):
  assets/clips/<SHOT_ID>.mp4     generated video per shot (any size; centre-cropped to 9:16)
  assets/audio/<VO_ID>.mp3|wav   voice-over lines (VO-N1, VO-W1 ...)
  assets/audio/<SFX_ID>.mp3|wav  sound effects (SFX-01 ...)
  assets/audio/MUS-01.mp3, MUS-02.mp3  music bed + stab

Video treatment: unified grade (slight teal/amber split, crushed blacks), film grain, vignette.
Audio: per-line placement, music ducked under VO, master loudness -14 LUFS / -1 dBTP (Reels/TikTok).

Usage:  python3 tools/assemble.py [--out output/barber-bidur-the-missing-files.mp4]
"""
import argparse, json, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S = json.loads((ROOT / "prompts" / "shots.json").read_text(encoding="utf-8"))
W, H, FPS = S["format"]["width"], S["format"]["height"], S["format"]["fps"]
CLIPS, AUDIO, GFX = ROOT / "assets" / "clips", ROOT / "assets" / "audio", ROOT / "graphics"

GRADE = ("eq=contrast=1.08:saturation=0.88:gamma=0.96,"
         "colorbalance=rs=-0.04:bs=0.05:rh=0.05:bh=-0.04,"
         "noise=alls=7:allf=t,vignette=PI/4.5")
FIT = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}"

def run(cmd):
    subprocess.run(cmd, check=True)

def find_audio(aid):
    for ext in (".wav", ".mp3", ".m4a", ".flac"):
        p = AUDIO / f"{aid}{ext}"
        if p.exists():
            return p
    return None

def shot_segment(sh, tmp):
    sid, dur = sh["id"], sh["dur"]
    out = tmp / f"seg_{sid}.mp4"
    clip = CLIPS / f"{sid}.mp4"
    enc = ["-an", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-t", f"{dur}", str(out)]
    if sid == "06":
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=black:s={W}x{H}:r={FPS}", *enc])
    elif sid == "07C":
        run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(GFX / "disclaimer.png"),
             "-vf", f"{FIT},fade=in:st=0:d=0.15", *enc])
    elif sid == "07B":
        # title over a darkened freeze of 07A's last frame (or plain dark red if 07A not generated yet)
        base = CLIPS / "07A.mp4"
        if base.exists():
            src = ["-sseof", "-0.1", "-i", str(base)]
            bg = f"[0:v]{FIT},trim=end_frame=1,loop=loop=-1:size=1,setpts=N/{FPS}/TB,eq=brightness=-0.25:saturation=0.7,{GRADE},zoompan=z='1+0.0009*on':d=1:s={W}x{H}:fps={FPS}[bg]"
        else:
            src = ["-f", "lavfi", "-i", f"color=0x160709:s={W}x{H}:r={FPS}"]
            bg = "[0:v]null[bg]"
        run(["ffmpeg", "-y", "-loglevel", "error", *src, "-loop", "1", "-i", str(GFX / "title_barber_bidur.png"),
             "-filter_complex", f"{bg};[1:v]format=rgba,colorchannelmixer=aa=1,fade=in:st=0:d=0.25:alpha=1[t];"
             "[bg][t]overlay=0:0:format=auto,eq=brightness=-0.55:enable='between(t,0,0.12)+between(t,0.2,0.26)'[v]",
             "-map", "[v]", *enc])
    elif clip.exists():
        vf = f"{FIT},{GRADE}"
        if sid == "05B" and (GFX / "classified_label.png").exists():
            # label composited on the folder; adjust x/y (or replace with a corner-pin) once the real clip exists
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(clip), "-loop", "1", "-i", str(GFX / "classified_label.png"),
                 "-filter_complex", f"[0:v]{vf}[b];[1:v]scale=640:-1,format=rgba,colorchannelmixer=aa=0.92[l];"
                 f"[b][l]overlay=(W-w)/2:H*0.36:shortest=1[v]", "-map", "[v]", *enc])
        else:
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(clip), "-vf", vf, *enc])
    else:
        run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(ROOT / "animatic" / "slates" / f"{sid}.png"),
             "-vf", FIT, *enc])
    return out

def build_video(tmp):
    segs = [shot_segment(sh, tmp) for sh in S["shots"]]
    lst = tmp / "segs.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in segs))
    out = tmp / "video.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(out)])
    return out

def build_audio(tmp, total):
    inputs, chains, vo_labels, bed_labels = [], [], [], []
    def add(path, at, label, gain_db, fade_out=0.0, dur=None, bucket=None):
        idx = len(inputs) // 2
        inputs.extend(["-i", str(path)])
        f = f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo"
        if dur: f += f",atrim=0:{dur},afade=t=out:st={max(dur-0.05,0)}:d=0.05"
        if fade_out: f += f",afade=t=out:st={max((dur or 0)-fade_out,0)}:d={fade_out}"
        f += f",volume={gain_db}dB,adelay={int(at*1000)}|{int(at*1000)}[{label}]"
        chains.append(f); bucket.append(label)
    for v in S["voiceover"]:
        p = find_audio(v["id"])
        if p: add(p, v["start"], v["id"].replace("-", "_"), 0, bucket=vo_labels)
    for x in S["sfx"]:
        p = find_audio(x["id"])
        if p: add(p, x["at"], x["id"].replace("-", "_"), -6, dur=x["dur"], bucket=bed_labels)
    m = S["music"]
    p = find_audio(m["id"])
    music = []
    if p: add(p, m["start"], "MUS01", -8, dur=m["dur"], bucket=music)  # hard stop at 34.0 by design
    p = find_audio(m["stab"]["id"])
    if p: add(p, m["stab"]["start"], "MUS02", -4, dur=m["stab"]["dur"], fade_out=1.5, bucket=bed_labels)
    out = tmp / "mix.wav"
    if not (vo_labels or bed_labels or music):
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{total}", str(out)])
        return out
    g = ";".join(chains)
    n = lambda l: "".join(f"[{x}]" for x in l)
    parts = []
    if vo_labels:
        g += f";{n(vo_labels)}amix=inputs={len(vo_labels)}:normalize=0,asplit=2[vo][vokey]"
        parts.append("[vo]")
    if music:
        if vo_labels:
            g += ";[MUS01][vokey]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[musd]"
        else:
            g += ";[MUS01]anull[musd]"
        parts.append("[musd]")
    elif vo_labels:
        g += ";[vokey]anullsink"
    parts += [f"[{b}]" for b in bed_labels]
    g += f";{''.join(parts)}amix=inputs={len(parts)}:normalize=0,apad,atrim=0:{total},loudnorm=I=-14:TP=-1:LRA=9[a]"
    run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", g, "-map", "[a]", "-ar", "48000", str(out)])
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "output" / "barber-bidur-the-missing-files.mp4"))
    a = ap.parse_args()
    total = sum(s["dur"] for s in S["shots"])
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        v, au = build_video(tmp), build_audio(tmp, total)
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(v), "-i", str(au), "-map", "0:v", "-map", "1:a",
             "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-profile:v", "high", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", f"{total}", a.out])
    missing = [s["id"] for s in S["shots"] if s["keyframe_prompt"] and not (CLIPS / f"{s['id']}.mp4").exists()]
    print(f"wrote {a.out}" + (f"  (slate stand-ins for: {', '.join(missing)})" if missing else ""))

if __name__ == "__main__":
    main()
