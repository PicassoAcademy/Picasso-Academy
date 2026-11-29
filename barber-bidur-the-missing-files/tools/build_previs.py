#!/usr/bin/env python3
"""Render free/local pre-production assets from prompts/shots.json.

Outputs:
  graphics/title_barber_bidur.png   transparent 1080x1920 brand title (07B)
  graphics/classified_label.png     transparent folder label to composite on 05B
  graphics/disclaimer.png           satire disclaimer card (07C)
  animatic/slates/*.png             one storyboard slate per shot
  animatic/animatic.mp4             timed 45s animatic (slates + burnt-in timecode)

Usage:  python3 tools/build_previs.py
Requires: Pillow with raqm (Hebrew RTL shaping) and ffmpeg.
"""
import json, math, random, subprocess, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "fonts"
W, H = 1080, 1920
SPEC = json.loads((ROOT / "prompts" / "shots.json").read_text(encoding="utf-8"))

def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size, layout_engine=ImageFont.Layout.RAQM)

OSWALD = "Oswald_700Bold.ttf"
HEEBO = "Heebo_400Regular.ttf"
HEEBO_XB = "Heebo_800ExtraBold.ttf"
HEEBO_BLK = "Heebo_900Black.ttf"

def is_he(s):
    return any("֐" <= c <= "׿" for c in s)

def text_w(f, s):
    return f.getlength(s, direction="rtl" if is_he(s) else "ltr")

def wrap(f, s, max_w):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(f, t) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def draw_lines(d, lines, f, y, fill, line_h, cx=W // 2, spacing_track=0):
    for ln in lines:
        rtl = is_he(ln)
        w_ = text_w(f, ln)
        d.text((cx - w_ / 2, y), ln, font=f, fill=fill, direction="rtl" if rtl else "ltr")
        y += line_h
    return y

def tracked(d, xy_center, s, f, fill, track):
    """Draw letter-spaced Latin text centred on xy_center."""
    widths = [f.getlength(c) for c in s]
    total = sum(widths) + track * (len(s) - 1)
    x = xy_center[0] - total / 2
    for c, cw in zip(s, widths):
        d.text((x, xy_center[1]), c, font=f, fill=fill)
        x += cw + track
    return total

# ---------------------------------------------------------------- graphics
def title_card():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    big, small = font(OSWALD, 150), font(OSWALD, 64)
    for layer, col in ((glow, (200, 20, 30, 255)), (img, (245, 240, 232, 255))):
        d = ImageDraw.Draw(layer)
        tracked(d, (W / 2, 700), "BARBER", big, col, 18)
        tracked(d, (W / 2, 870), "BIDUR", big, col, 18)
    glow = glow.filter(ImageFilter.GaussianBlur(28))
    out = Image.alpha_composite(glow, img)
    d = ImageDraw.Draw(out)
    d.rectangle((W / 2 - 260, 1080, W / 2 + 260, 1084), fill=(200, 20, 30, 255))
    tracked(d, (W / 2, 1110), "WE'RE BACK.", small, (220, 30, 40, 255), 14)
    out.save(ROOT / "graphics" / "title_barber_bidur.png")

def classified_label():
    lw, lh = 900, 620
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rnd = random.Random(7)
    # aged paper label
    d.rectangle((40, 60, lw - 40, 300), fill=(232, 224, 205, 255), outline=(60, 50, 40, 255), width=4)
    for _ in range(1800):
        x, y = rnd.randint(42, lw - 42), rnd.randint(62, 298)
        g = rnd.randint(190, 225)
        d.point((x, y), fill=(g, g - 8, g - 25, 255))
    tracked(d, (lw / 2, 120), "BARBER BIDUR", font(OSWALD, 104), (25, 22, 20, 255), 10)
    tracked(d, (lw / 2, 255), "CASE FILE  No. 047", font(OSWALD, 30), (70, 60, 50, 255), 6)
    # rubber stamp
    st = Image.new("RGBA", (760, 200), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.rectangle((8, 8, 752, 192), outline=(190, 25, 30, 235), width=10)
    tracked(sd, (380, 30), "CLASSIFIED", font(OSWALD, 120), (190, 25, 30, 235), 12)
    # stamp ink wear
    mask = Image.new("L", st.size, 255)
    md = ImageDraw.Draw(mask)
    for _ in range(2600):
        x, y = rnd.randint(0, 759), rnd.randint(0, 199)
        md.ellipse((x, y, x + rnd.randint(1, 4), y + rnd.randint(1, 4)), fill=rnd.randint(0, 120))
    st.putalpha(Image.composite(st.getchannel("A"), Image.new("L", st.size, 0), mask))
    st = st.rotate(-7, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(st, ((lw - st.width) // 2, 290))
    img.save(ROOT / "graphics" / "classified_label.png")

def disclaimer():
    img = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font(HEEBO, 40)
    lines = ["סאטירה.", "כל הדמויות, העדויות והאירועים בסרטון", "בדיוניים ומבוימים ונוצרו באמצעות AI."]
    draw_lines(d, lines, f, 1240, (170, 170, 170), 62)
    tracked(d, (W / 2, 1480), "BARBER BIDUR", font(OSWALD, 34), (120, 120, 120), 8)
    img.save(ROOT / "graphics" / "disclaimer.png")

# ---------------------------------------------------------------- animatic
def vo_for(shot):
    s0, s1 = shot["start"], shot["start"] + shot["dur"]
    return [v for v in SPEC["voiceover"] if s0 <= v["start"] < s1]

def slate(shot):
    sid = shot["id"]
    if sid == "06":
        img = Image.new("RGB", (W, H), (0, 0, 0))
    elif sid == "07C":
        img = Image.open(ROOT / "graphics" / "disclaimer.png").convert("RGB")
    elif sid == "07B":
        img = Image.new("RGB", (W, H), (22, 8, 10))
        img.paste(Image.open(ROOT / "graphics" / "title_barber_bidur.png"), (0, 0),
                  Image.open(ROOT / "graphics" / "title_barber_bidur.png"))
    else:
        img = Image.new("RGB", (W, H), (16, 17, 20))
        d = ImageDraw.Draw(img)
        # frame / safe-area guides
        d.rectangle((60, 300, W - 60, 1460), outline=(70, 75, 85), width=3)
        d.rectangle((60, 1536, W - 60, 1540), fill=(120, 40, 40))  # bottom UI-safe line (80%)
        f_desc = font(HEEBO, 34)
        y = 340
        for label, key in (("ENV", "environment"), ("LIGHT", "lighting"), ("FRAME", "composition"),
                           ("LENS", "lens"), ("MOVE", "camera_move"), ("ACTION", "body_language")):
            d.text((90, y), label, font=font(OSWALD, 30), fill=(200, 60, 60))
            y += 40
            txt = shot[key]
            if len(txt) > 120: txt = txt[:117].rsplit(" ", 1)[0] + "…"
            for ln in textwrap.wrap(txt, 50):
                if y > 1410: break
                d.text((90, y), ln, font=f_desc, fill=(205, 205, 210)); y += 44
            y += 14
            if y > 1400: break
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 250), fill=(0, 0, 0))
    d.text((60, 40), f"SHOT {sid}", font=font(OSWALD, 84), fill=(235, 235, 235))
    d.text((60, 150), f'{shot["scene"]}   ·   {shot["dur"]:.1f}s   ·   {shot["start"]:.1f}–{shot["start"]+shot["dur"]:.1f}',
           font=font(OSWALD, 36), fill=(200, 60, 60))
    lines_vo = vo_for(shot)
    if lines_vo:
        f = font(HEEBO_XB, 50)
        y = 1580
        for v in lines_vo:
            tag = v["speaker"]
            d.text((60, y), tag, font=font(OSWALD, 28), fill=(150, 150, 150))
            for ln in wrap(f, v["text_he"], W - 140):
                w_ = text_w(f, ln)
                d.text((W - 60 - w_, y + 30), ln, font=f, fill=(255, 255, 255), direction="rtl")
                y += 66
            y += 40
    out = ROOT / "animatic" / "slates" / f"{sid}.png"
    img.save(out)
    return out

def animatic():
    sl_dir = ROOT / "animatic" / "slates"; sl_dir.mkdir(parents=True, exist_ok=True)
    concat = []
    for shot in SPEC["shots"]:
        p = slate(shot)
        concat.append(f"file '{p.as_posix()}'\nduration {shot['dur']}")
    concat.append(f"file '{p.as_posix()}'")  # concat demuxer needs the last file repeated
    lst = ROOT / "animatic" / "slates.txt"
    lst.write_text("\n".join(concat) + "\n")
    total = sum(s["dur"] for s in SPEC["shots"])
    tc_font = (FONTS / OSWALD).as_posix()
    vf = (f"fps=24,format=yuv420p,drawtext=fontfile={tc_font}:fontsize=40:fontcolor=white@0.85:"
          f"x=w-tw-60:y=60:text='%{{pts\\:hms}}'")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                    "-vf", vf, "-t", f"{total}", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
                    "-c:a", "aac", "-shortest", str(ROOT / "animatic" / "animatic.mp4")], check=True)
    lst.unlink()

if __name__ == "__main__":
    (ROOT / "graphics").mkdir(exist_ok=True)
    title_card(); classified_label(); disclaimer(); animatic()
    print("ok")
