#!/usr/bin/env python3
"""Generate 04-storyboard.md and 05-prompts.md from prompts/shots.json (single source of truth)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S = json.loads((ROOT / "prompts" / "shots.json").read_text(encoding="utf-8"))

def tc(t):
    return f"0:{t:04.1f}"

def vo_in(shot):
    a, b = shot["start"], shot["start"] + shot["dur"]
    return [v for v in S["voiceover"] if a <= v["start"] < b]

def sfx_in(shot):
    a, b = shot["start"], shot["start"] + shot["dur"]
    return [x for x in S["sfx"] if a <= x["at"] < b]

# ------------------------------------------------------------------ storyboard
sb = ["# 04 · Storyboard — BARBER BIDUR: THE MISSING FILES", "",
      f"פורמט: {S['format']['width']}×{S['format']['height']} · {S['format']['fps']}fps · אורך: {sum(s['dur'] for s in S['shots']):.1f} שניות.",
      "קובץ זה נוצר אוטומטית מ-`prompts/shots.json` ע\"י `tools/build_docs.py` — לא לערוך ידנית.",
      "אנימטיק מתוזמן: `animatic/animatic.mp4` · סלייטים: `animatic/slates/`.", "",
      "| שוט | זמן | משך | סצנה | מה רואים | קול |", "|---|---|---|---|---|---|"]
for sh in S["shots"]:
    see = sh["environment"].split(".")[0]
    vo = " / ".join(f"{v['speaker']}: {v['text_he']}" for v in vo_in(sh)) or "—"
    sb.append(f"| {sh['id']} | {tc(sh['start'])}–{tc(sh['start']+sh['dur'])} | {sh['dur']:.1f}s | {sh['scene']} | {see} | {vo} |")
sb.append("")
for sh in S["shots"]:
    sb += [f"## {sh['id']} — {sh['scene']}  ({tc(sh['start'])}–{tc(sh['start']+sh['dur'])}, {sh['dur']:.1f}s)", "",
           f"![slate](animatic/slates/{sh['id']}.png)".replace("animatic/", "animatic/"), "",
           f"- **תמונה:** {sh['environment']}",
           f"- **תאורה:** {sh['lighting']}",
           f"- **קומפוזיציה:** {sh['composition']}",
           f"- **עדשה / תנועה:** {sh['lens']} · {sh['camera_move']}",
           f"- **משחק / שפת גוף:** {sh['body_language']}",
           f"- **סאונד:** {sh['audio']}"]
    for v in vo_in(sh):
        sb.append(f"- **{v['speaker']} @ {tc(v['start'])}:** {v['text_he']}")
    for x in sfx_in(sh):
        sb.append(f"- **{x['id']} @ {tc(x['at'])}:** {x['prompt']}")
    sb.append(f"- **Pipeline:** {sh['pipeline']}")
    sb.append("")
(ROOT / "04-storyboard.md").write_text("\n".join(sb), encoding="utf-8")

# ------------------------------------------------------------------ prompts
pr = ["# 05 · Prompts — ready to paste", "",
      "נוצר אוטומטית מ-`prompts/shots.json`. כל פרומפט כבר כולל את בלוק הסטייל הגלובלי. ",
      "סדר עבודה לכל שוט: **Keyframe (תמונה)** → אישור → **Motion (וידאו מתמונה)** → אישור.", "",
      "## Global style block", "", "```", S["global_style"], "```", "",
      "## Global negative", "", "```", S["global_negative"], "```", ""]
for sh in S["shots"]:
    pr += [f"## SHOT {sh['id']} — {sh['scene']}", "",
           f"| | |", "|---|---|",
           f"| דמויות | {', '.join(sh['characters']) or '—'} |",
           f"| משך בעריכה | {sh['dur']:.1f}s (ליצור 5s ולחתוך) |" if sh["motion_prompt"] else f"| משך | {sh['dur']:.1f}s |",
           f"| סביבה | {sh['environment']} |",
           f"| תאורה | {sh['lighting']} |",
           f"| קומפוזיציה | {sh['composition']} |",
           f"| עדשה | {sh['lens']} |",
           f"| תנועת מצלמה | {sh['camera_move']} |",
           f"| שפת גוף | {sh['body_language']} |",
           f"| Lip-sync | {sh['lipsync']} |",
           f"| Pipeline | {sh['pipeline']} |", ""]
    if sh["keyframe_prompt"]:
        pr += ["**Keyframe prompt** (9:16, 2K):", "", "```", sh["keyframe_prompt"] + " " + S["global_style"], "```", ""]
    if sh["motion_prompt"]:
        pr += ["**Motion / performance prompt:**", "", "```", sh["motion_prompt"], "```", ""]
    if sh["negative_extra"]:
        pr += ["**Negative prompt:**", "", "```", sh["negative_extra"] + ", " + S["global_negative"], "```", ""]
    if not sh["keyframe_prompt"]:
        pr += ["_שוט גרפי / מקומי — מופק ב-ffmpeg ללא עלות (ראה Pipeline)._", ""]

pr += ["## Voice-over — TTS inputs (eleven_v3)", "", "| ID | דובר | Voice | התחלה | טקסט ל-TTS |", "|---|---|---|---|---|"]
for v in S["voiceover"]:
    vv = S["voices"][v["speaker"]]
    pr.append(f"| {v['id']} | {v['speaker']} | {vv['voice_name']} (`{vv['voice_id']}`) | {tc(v['start'])} | {v['tts_input']} |")
pr += ["", "## Sound effects (eleven_text_to_sound_v3)", "", "| ID | @ | משך | Prompt |", "|---|---|---|---|"]
for x in S["sfx"]:
    pr.append(f"| {x['id']} | {tc(x['at'])} | {x['dur']}s | {x['prompt']} |")
m = S["music"]
pr += ["", "## Music (eleven_music_v2_5, instrumental)", "",
       f"**{m['id']}** ({tc(m['start'])}–{tc(m['end'])}, {m['dur']}s):", "", "```", m["prompt"], "```", "",
       f"**{m['stab']['id']}** ({tc(m['stab']['start'])}, {m['stab']['dur']}s):", "", "```", m["stab"]["prompt"], "```", ""]
(ROOT / "05-prompts.md").write_text("\n".join(pr), encoding="utf-8")
print("ok")
