# 05 · Prompts — ready to paste

נוצר אוטומטית מ-`prompts/shots.json`. כל פרומפט כבר כולל את בלוק הסטייל הגלובלי. 
סדר עבודה לכל שוט: **Keyframe (תמונה)** → אישור → **Motion (וידאו מתמונה)** → אישור.

## Global style block

```
Photorealistic cinematic film still from a prestige true-crime docuseries. Shot on ARRI Alexa 35 with vintage anamorphic-look primes, framed vertical 9:16. Kodak Vision3 500T film emulation, fine organic grain, deep crushed blacks with detail held in the shadows, cold steel-teal shadows against warm sodium-amber practical lights, light volumetric haze, shallow depth of field, subtle halation on highlights. Real skin texture with pores and imperfections, real fabric creases, dust in the air. Restrained documentary realism, no glamour retouching.
```

## Global negative

```
cartoon, anime, illustration, painting, 3D render, CGI look, video-game look, plastic or waxy skin, airbrushed skin, doll eyes, dead eyes, uncanny smile, extra fingers, fused fingers, deformed hands, warped face, asymmetrical eyes, face morphing, identity drift, flickering textures, jittery motion, rubbery motion, over-sharpening, HDR halos, oversaturated colours, stock-photo look, corporate avatar, presenter looking into lens, watermark, logo, captions, subtitles, gibberish text, malformed letters, Hebrew text, real celebrity likeness, police badges or real insignia, real brand logos, weapons, blood, gore
```

## SHOT 01A — 01 THE EMPTY CHAIR

| | |
|---|---|
| דמויות | PROP: THE CHAIR |
| משך בעריכה | 4.5s (ליצור 5s ולחתוך) |
| סביבה | An abandoned old-school barbershop at night. Cracked black-and-white checkerboard floor with a thin layer of dust and a few drifts of cut hair, one long wall of tarnished mirrors with desilvered patches, a dead neon tube above the mirror, a row of empty shelves, a sheet of newspaper on the floor, rain-streaked front window with street light bleeding in. |
| תאורה | Near darkness. One cold sodium street lamp through the window as a hard backlight raking across the floor; a single flickering fluorescent tube at the back; haze catching the light shafts. The chair sits in a pool of light, everything around falls off to black. |
| קומפוזיציה | Symmetrical centre-frame, low camera height (knee level), chair in the lower-middle third, long negative space above for title-safe area, mirror reflections recede into darkness. |
| עדשה | 24mm, T2.0, slight anamorphic oval bokeh |
| תנועת מצלמה | Very slow, steady dolly-in on a straight line toward the chair, about 1.5 metres over the shot, no shake, ends still on a medium-wide. |
| שפת גוף | No people. The only motion: dust drifting in the light shaft, the fluorescent tube flickering twice, a very slight sway of a barber cape hanging on a hook. |
| Lip-sync | none |
| Pipeline | keyframe (gemini-3-pro-image, 9:16 2K) -> image-to-video (veo-3.1-generate-001, start_frame, audio OFF / discarded) |

**Keyframe prompt** (9:16, 2K):

```
A wide, low-angle film still of THE CHAIR: a vintage 1960s hydraulic barber chair with cracked oxblood leather, chrome armrests with rust pitting and a worn chrome footrest, standing alone at the centre of an abandoned barbershop at night. Around it: cracked black-and-white checkerboard floor with dust and a few drifts of cut hair, a long wall of tarnished, partly desilvered mirrors, a dead neon tube, empty shelves, a black barber cape hanging on a wall hook, rain-streaked shop window. A cold sodium street lamp rakes in through the window, haze catches the light, one fluorescent tube glows weakly at the back. Symmetrical composition, knee-height camera, chair in the lower-middle third, deep darkness above. 24mm lens, shallow depth of field. Vertical 9:16. Photorealistic cinematic film still from a prestige true-crime docuseries. Shot on ARRI Alexa 35 with vintage anamorphic-look primes, framed vertical 9:16. Kodak Vision3 500T film emulation, fine organic grain, deep crushed blacks with detail held in the shadows, cold steel-teal shadows against warm sodium-amber practical lights, light volumetric haze, shallow depth of field, subtle halation on highlights. Real skin texture with pores and imperfections, real fabric creases, dust in the air. Restrained documentary realism, no glamour retouching.
```

**Motion / performance prompt:**

```
Static abandoned barbershop at night. The camera performs a very slow, perfectly steady dolly-in straight toward the empty vintage barber chair, travelling about one and a half metres, then settles. Dust particles drift through the shaft of cold street light; the fluorescent tube at the back flickers twice; the hanging barber cape sways very slightly. No people, no other movement. Prestige true-crime docuseries cinematography, film grain, deep blacks.
```

**Negative prompt:**

```
people, ghost, figure in mirror, camera shake, fast motion, chair moving, text on window, cartoon, anime, illustration, painting, 3D render, CGI look, video-game look, plastic or waxy skin, airbrushed skin, doll eyes, dead eyes, uncanny smile, extra fingers, fused fingers, deformed hands, warped face, asymmetrical eyes, face morphing, identity drift, flickering textures, jittery motion, rubbery motion, over-sharpening, HDR halos, oversaturated colours, stock-photo look, corporate avatar, presenter looking into lens, watermark, logo, captions, subtitles, gibberish text, malformed letters, Hebrew text, real celebrity likeness, police badges or real insignia, real brand logos, weapons, blood, gore
```

## SHOT 01B — 01 THE EMPTY CHAIR

| | |
|---|---|
| דמויות | PROP: THE CHAIR, PROP: THE CLIPPER |
| משך בעריכה | 4.0s (ליצור 5s ולחתוך) |
| סביבה | Same barbershop, the counter beside the chair: THE CLIPPER lying on its side, a coiled cord, a steel comb, an open jar of barbicide gone cloudy, scattered short dark hair clippings on the counter and on the chair headrest. |
| תאורה | Hard raking sodium backlight from the window, edge-lighting the chrome; a faint cold fill from the mirror; most of the frame in shadow. |
| קומפוזיציה | Macro/close-up, clipper in the foreground right, chair headrest out of focus behind on the left, rack-focus target. |
| עדשה | 100mm macro, T2.8 |
| תנועת מצלמה | Slow push-in with a rack focus from the clipper blade to the empty chair headrest. |
| שפת גוף | No people. The clipper's blade is still; one cut hair drifts down off the counter edge. |
| Lip-sync | none |
| Pipeline | keyframe (gemini-3-pro-image, ref: 01A keyframe for chair identity) -> image-to-video (kling-3-pro, start_frame) |

**Keyframe prompt** (9:16, 2K):

```
A macro close-up film still on a barbershop counter at night. In the sharp foreground lies THE CLIPPER: a black professional cordless hair clipper with a gold metal blade, resting on its side next to a steel comb and a cloudy jar of blue disinfectant, short dark hair clippings scattered on the dusty counter. Behind it, out of focus, the cracked oxblood leather headrest of a vintage barber chair with chrome details. Hard raking cold street light from the side glints on the gold blade and chrome; the rest falls into deep shadow. 100mm macro lens, very shallow depth of field. Vertical 9:16. Photorealistic cinematic film still from a prestige true-crime docuseries. Shot on ARRI Alexa 35 with vintage anamorphic-look primes, framed vertical 9:16. Kodak Vision3 500T film emulation, fine organic grain, deep crushed blacks with detail held in the shadows, cold steel-teal shadows against warm sodium-amber practical lights, light volumetric haze, shallow depth of field, subtle halation on highlights. Real skin texture with pores and imperfections, real fabric creases, dust in the air. Restrained documentary realism, no glamour retouching.
```

**Motion / performance prompt:**

```
Macro shot on a dark barbershop counter. The camera pushes in slowly while the focus racks from the gold blade of the black hair clipper in the foreground to the empty cracked leather headrest of the barber chair behind it, then holds. A single cut hair slides off the edge of the counter and falls. Everything else is still. Cold raking light, deep shadows, film grain.
```

**Negative prompt:**

```
hands, people, clipper moving by itself, sparks, text, brand logo on clipper, cartoon, anime, illustration, painting, 3D render, CGI look, video-game look, plastic or waxy skin, airbrushed skin, doll eyes, dead eyes, uncanny smile, extra fingers, fused fingers, deformed hands, warped face, asymmetrical eyes, face morphing, identity drift, flickering textures, jittery motion, rubbery motion, over-sharpening, HDR halos, oversaturated colours, stock-photo look, corporate avatar, presenter looking into lens, watermark, logo, captions, subtitles, gibberish text, malformed letters, Hebrew text, real celebrity likeness, police badges or real insignia, real brand logos, weapons, blood, gore
```

## SHOT 02 — 02 WITNESS 01

| | |
|---|---|
| דמויות | W1 |
| משך בעריכה | 5.0s (ליצור 5s ולחתוך) |
| סביבה | A bare interview room: raw concrete wall, one tall frosted window behind the subject, a single metal chair, a steel table edge in the foreground, a paper coffee cup. |
| תאורה | Strong backlight from the frosted window and a hidden softbox behind him: the face is a complete silhouette, only a thin rim of light along the ear, the grey stubble on the jawline, the shoulders and the top of the buzzcut. Haze glows around the head. No front fill at all. |
| קומפוזיציה | Medium close-up, subject slightly left of centre, eye-level, head and shoulders, the bright window fills the right half of the frame, foreground table edge out of focus. |
| עדשה | 50mm, T1.8 |
| תנועת מצלמה | Locked-off tripod with an almost imperceptible push-in (2-3% over the shot). |
| שפת גוף | Heavy, weary. He sits leaning forward, elbows on knees, hands loosely clasped; at the start he exhales and drops his head slightly, then lifts it a little as he speaks; small jaw movement visible in the silhouette, shoulders rise and fall with a sigh. |
| Lip-sync | not required (silhouette); if any mouth outline reads, run sync-lipsync-v3 on the clip with VO-W1 |
| Pipeline | keyframe (gemini-3-pro-image, W1 bible) -> image-to-video (kling-3-pro, start_frame, prompt includes subtle jaw/breath motion). NO lip-sync model: face is in full silhouette; the dialogue audio is laid over in the edit. |

**Keyframe prompt** (9:16, 2K):

```
A medium close-up film still in a bare concrete interview room. W1, a heavy-set Israeli man of about 58 with broad shoulders, a short grey buzzcut and thick silver stubble, wearing a worn black zip hoodie, sits leaning forward on a metal chair with his hands loosely clasped. He is in complete silhouette against a tall, glowing frosted window behind him: his face is entirely dark and unreadable, only a thin rim of light traces his ear, the stubble on his jawline, his shoulders and the top of his head. Haze glows around him. The out-of-focus edge of a steel table and a paper coffee cup sit in the foreground. 50mm lens, eye-level, documentary interview framing, subject left of centre. Vertical 9:16. Photorealistic cinematic film still from a prestige true-crime docuseries. Shot on ARRI Alexa 35 with vintage anamorphic-look primes, framed vertical 9:16. Kodak Vision3 500T film emulation, fine organic grain, deep crushed blacks with detail held in the shadows, cold steel-teal shadows against warm sodium-amber practical lights, light volumetric haze, shallow depth of field, subtle halation on highlights. Real skin texture with pores and imperfections, real fabric creases, dust in the air. Restrained documentary realism, no glamour retouching.
```

**Motion / performance prompt:**

```
Documentary interview shot. The man in silhouette against the bright frosted window exhales heavily, his shoulders drop, his head lowers slightly and then lifts a little as he begins to talk; subtle jaw movement in the silhouette, small natural breathing motion, his clasped hands tighten once. The face stays completely dark. Locked-off camera with an almost imperceptible slow push-in. Haze drifting in the backlight. Film grain, true-crime docuseries look.
```

**Negative prompt:**

```
visible facial features, front light, face lit, eyes visible, exaggerated mouth movement, talking to camera, gesturing wildly, cartoon, anime, illustration, painting, 3D render, CGI look, video-game look, plastic or waxy skin, airbrushed skin, doll eyes, dead eyes, uncanny smile, extra fingers, fused fingers, deformed hands, warped face, asymmetrical eyes, face morphing, identity drift, flickering textures, jittery motion, rubbery motion, over-sharpening, HDR halos, oversaturated colours, stock-photo look, corporate avatar, presenter looking into lens, watermark, logo, captions, subtitles, gibberish text, malformed letters, Hebrew text, real celebrity likeness, police badges or real insignia, real brand logos, weapons, blood, gore
```

## SHOT 03 — 03 WITNESS 02

| | |
|---|---|
| דמויות | W2 |
| משך בעריכה | 5.5s (ליצור 5s ולחתוך) |
| סביבה | The back room of a working barbershop after hours: a mirror edge, a shelf with clipper guards and spray bottles out of focus, a ring light switched off, a phone face-up on his knee glowing faintly. |
| תאורה | Hard side key from the left (a single bare bulb) creating Rembrandt light: the left half of the face lit, the right half in deep shadow; cold teal edge from a mirror reflection on the right; the phone screen throws a faint blue light on his hand. |
| קומפוזיציה | Close-up, subject on the right third, looking slightly off-lens to the left at an unseen interviewer, a slight 6-degree Dutch tilt, headroom tight. |
| עדשה | 35mm, T2.0, slightly closer than comfortable |
| תנועת מצלמה | Slow lateral slide from right to left (about 20 cm) on a slider, for parallax against the background. |
| שפת גוף | Restless, half-amused, half-nervous. He fiddles with a black comb between his fingers, gives a short incredulous half-laugh before speaking, eyebrows up on 'מתפוצצת', a small shake of the head. |
| Lip-sync | required (OmniHuman 1.5 from still + audio) |
| Pipeline | keyframe (gemini-3-pro-image, W2 bible) + VO-W2 audio (with 0.5s lead silence) -> bytedance-omnihuman-v1.5 (image+audio, 1080p). Fallback: kling-3-pro i2v -> sync-lipsync-v3. |

**Keyframe prompt** (9:16, 2K):

```
A close-up film still of W2, a slim Israeli man of about 29 with a sharp skin-fade haircut and crisp line-up, a short dark beard, a small silver hoop earring in his left ear and a plain black t-shirt. He sits in the dim back room of a barbershop after hours, turning a black comb between his fingers, looking slightly off-camera to the left with a half-amused, uneasy expression. A single bare bulb on the left creates hard Rembrandt lighting: the left side of his face is lit with visible skin pores and beard texture, the right side falls into deep shadow; a cold teal reflection edges the right side. Out-of-focus shelves with clipper guards and spray bottles behind him; a phone glows faintly on his knee. 35mm lens, close-up, subject on the right third, slight Dutch tilt. Vertical 9:16. Photorealistic cinematic film still from a prestige true-crime docuseries. Shot on ARRI Alexa 35 with vintage anamorphic-look primes, framed vertical 9:16. Kodak Vision3 500T film emulation, fine organic grain, deep crushed blacks with detail held in the shadows, cold steel-teal shadows against warm sodium-amber practical lights, light volumetric haze, shallow depth of field, subtle halation on highlights. Real skin texture with pores and imperfections, real fabric creases, dust in the air. Restrained documentary realism, no glamour retouching.
```

**Motion / performance prompt:**

```
Performance: restless, half-amused and nervous. He gives a short incredulous half-laugh, then speaks to someone just off-camera to his left, eyebrows rising on the last word, a small shake of the head, his fingers turning the comb. Natural blinking, subtle head movement, no exaggerated expressions.
```

**Negative prompt:**

```
looking into lens, smiling broadly, symmetrical lighting, bright room, extra earrings, tattoos on face, cartoon, anime, illustration, painting, 3D render, CGI look, video-game look, plastic or waxy skin, airbrushed skin, doll eyes, dead eyes, uncanny smile, extra fingers, fused fingers, deformed hands, warped face, asymmetrical eyes, face morphing, identity drift, flickering textures, jittery motion, rubbery motion, over-sharpening, HDR halos, oversaturated colours, stock-photo look, corporate avatar, presenter looking into lens, watermark, logo, captions, subtitles, gibberish text, malformed letters, Hebrew text, real celebrity likeness, police badges or real insignia, real brand logos, weapons, blood, gore
```

## SHOT 04 — 04 WITNESS 03

| | |
|---|---|
| דמויות | W3 |
| משך בעריכה | 6.5s (ליצור 5s ולחתוך) |
| סביבה | A small, slightly too-neat salon office: a cracked leather two-seater couch, a framed blank certificate on the wall (no readable text), a dead orchid, venetian blinds. |
| תאורה | Top light from a single overhead lamp (shadows in the eye sockets and under the cheekbones), a sickly green-tinted fluorescent spill from the corridor behind, venetian-blind stripes across the back wall. |
| קומפוזיציה | Tight close-up, three-quarter angle, camera slightly above eye-level looking down (making her feel smaller), subject centred-left, arm crossed in frame. |
| עדשה | 85mm, T1.8, handheld |
| תנועת מצלמה | Gentle handheld breathing, a slow creep-in of about 10 cm, no shake. |
| שפת גוף | Uncomfortable. Sitting on the edge of the couch, arms crossed tight; before answering she glances sideways off-frame to her right as if checking the door, swallows, touches her earring, then looks back toward the interviewer and speaks quietly. |
| Lip-sync | required (OmniHuman 1.5) |
| Pipeline | keyframe (gemini-3-pro-image, W3 bible) + VO-W3 audio padded with 1.6s lead silence -> bytedance-omnihuman-v1.5 (prompt directs the look-away in the silent lead). Fallback: 04a kling-3-pro i2v look-away (1.6s) + 04b OmniHuman line, cut on the eye-line. |

**Keyframe prompt** (9:16, 2K):

```
A tight three-quarter close-up film still of W3, an Israeli woman of about 45 with dark auburn hair pulled into a tight low bun, small gold stud earrings, light freckles and fine lines around the eyes, wearing a dark charcoal blazer over a black top. She sits on the edge of a cracked leather couch in a small salon office, arms crossed tightly, visibly uncomfortable, eyes looking slightly off-camera. A single overhead lamp casts top light, putting shadows in her eye sockets and under her cheekbones; a sickly green fluorescent spill comes from the corridor behind; venetian-blind stripes fall across the back wall. Camera slightly above eye level looking down, 85mm lens, very shallow depth of field, real skin texture. Vertical 9:16. Photorealistic cinematic film still from a prestige true-crime docuseries. Shot on ARRI Alexa 35 with vintage anamorphic-look primes, framed vertical 9:16. Kodak Vision3 500T film emulation, fine organic grain, deep crushed blacks with detail held in the shadows, cold steel-teal shadows against warm sodium-amber practical lights, light volumetric haze, shallow depth of field, subtle halation on highlights. Real skin texture with pores and imperfections, real fabric creases, dust in the air. Restrained documentary realism, no glamour retouching.
```

**Motion / performance prompt:**

```
Performance: tense and uncomfortable. During the first silence she glances sideways to her right as if checking a door, swallows, touches her earring, then turns her eyes back toward the interviewer just off-camera and speaks quietly and carefully. Arms stay crossed. Natural blinking, small head movement, no exaggerated expressions.
```

**Negative prompt:**

```
smiling, looking into lens, glamour makeup, bright beauty lighting, jewellery changing, hair changing, cartoon, anime, illustration, painting, 3D render, CGI look, video-game look, plastic or waxy skin, airbrushed skin, doll eyes, dead eyes, uncanny smile, extra fingers, fused fingers, deformed hands, warped face, asymmetrical eyes, face morphing, identity drift, flickering textures, jittery motion, rubbery motion, over-sharpening, HDR halos, oversaturated colours, stock-photo look, corporate avatar, presenter looking into lens, watermark, logo, captions, subtitles, gibberish text, malformed letters, Hebrew text, real celebrity likeness, police badges or real insignia, real brand logos, weapons, blood, gore
```

## SHOT 05A — 05 THE INVESTIGATION

| | |
|---|---|
| דמויות | INVESTIGATOR (back/shoulder only) |
| משך בעריכה | 2.0s (ליצור 5s ולחתוך) |
| סביבה | A cramped investigation office at night: a cork investigation board covered with red string, polaroids (an empty barber chair, a pair of clippers, the back of a man's head with a fresh fade, a shop front at night), printed screenshots of generic unreadable group-chat bubbles, sticky notes with scribbles, a city map, newspaper clippings with illegible headlines. |
| תאורה | A green banker's desk lamp in the foreground, venetian-blind shadows sweeping across the board, cold blue moonlight from a window. |
| קומפוזיציה | The board fills the frame; the investigator's shoulder and the back of his head as a dark foreground silhouette on the left edge. |
| עדשה | 32mm, T2.0 |
| תנועת מצלמה | Fast-but-smooth push-in toward the centre of the board where the red strings converge on a polaroid of the empty chair. |
| שפת גוף | The investigator is motionless, studying the board. |
| Lip-sync | none |
| Pipeline | keyframe (gemini-3-pro-image) -> image-to-video (kling-3-pro) |

**Keyframe prompt** (9:16, 2K):

```
A film still of a cramped investigation office at night. A cork investigation board fills the frame, covered with red string connecting polaroid photos — an empty vintage barber chair, a black hair clipper with a gold blade, the back of a man's head with a fresh skin fade, a barbershop front at night — plus printed screenshots of generic group-chat message bubbles with unreadable blurred text, yellow sticky notes with scribbles, a city map and old newspaper clippings with illegible headlines. All the red strings converge on the polaroid of the empty chair. On the left edge of the frame, the dark silhouette of a man's shoulder and the back of his head in a white shirt. A green banker's lamp glows in the foreground; venetian-blind shadows fall across the board; cold moonlight from a window. 32mm lens. Vertical 9:16. Photorealistic cinematic film still from a prestige true-crime docuseries. Shot on ARRI Alexa 35 with vintage anamorphic-look primes, framed vertical 9:16. Kodak Vision3 500T film emulation, fine organic grain, deep crushed blacks with detail held in the shadows, cold steel-teal shadows against warm sodium-amber practical lights, light volumetric haze, shallow depth of field, subtle halation on highlights. Real skin texture with pores and imperfections, real fabric creases, dust in the air. Restrained documentary realism, no glamour retouching.
```

**Motion / performance prompt:**

```
Investigation board at night. The camera pushes in smoothly and fairly quickly toward the centre of the board where all the red strings converge on the polaroid of the empty barber chair, then stops. The venetian-blind shadows drift slightly as a car passes outside. The man in the foreground stays still. Film grain, true-crime docuseries look.
```

**Negative prompt:**

```
readable text, real faces in photos, real people, legible names, police logos, weapons, crime-scene tape, cartoon, anime, illustration, painting, 3D render, CGI look, video-game look, plastic or waxy skin, airbrushed skin, doll eyes, dead eyes, uncanny smile, extra fingers, fused fingers, deformed hands, warped face, asymmetrical eyes, face morphing, identity drift, flickering textures, jittery motion, rubbery motion, over-sharpening, HDR halos, oversaturated colours, stock-photo look, corporate avatar, presenter looking into lens, watermark, logo, captions, subtitles, gibberish text, malformed letters, Hebrew text, real celebrity likeness, police badges or real insignia, real brand logos, weapons, blood, gore
```

## SHOT 05B — 05 THE INVESTIGATION

| | |
|---|---|
| דמויות | INVESTIGATOR (hands only) |
| משך בעריכה | 2.0s (ליצור 5s ולחתוך) |
| סביבה | Desk surface: worn green leather desk pad, a thick manila case folder with a red stamp area and a white label area left blank, a mug ring, reading glasses. |
| תאורה | Green banker's lamp from top-left, hard pool of warm light on the folder, everything else in darkness. |
| קומפוזיציה | Top-down overhead, folder centred, hands entering from the bottom of the frame. |
| עדשה | 40mm, overhead rig |
| תנועת מצלמה | Static overhead with a tiny downward creep. |
| שפת גוף | Deliberate, ritual-like: two hands with rolled-up white shirt sleeves and an analog wristwatch with a cracked crystal press the folder flat, then lift the cover open in one decisive motion. |
| Lip-sync | none |
| Pipeline | keyframe (gemini-3-pro-image, folder generated with a BLANK label area) -> image-to-video (kling-3-pro) -> composite 'BARBER BIDUR — CLASSIFIED' label locally (graphics/classified_label.png, motion-tracked or locked; the folder lies flat so a corner-pin is enough). |

**Keyframe prompt** (9:16, 2K):

```
A top-down overhead film still of a worn green leather desk pad under a green banker's lamp at night. In the centre lies a thick, battered manila case folder, closed, with a large blank white label rectangle on its cover and an empty red-bordered stamp box. Two male hands with rolled-up white shirt sleeves enter from the bottom of the frame and rest flat on the folder; the left wrist wears an analog watch with a cracked crystal. A coffee-mug ring stains the desk; a pair of reading glasses lies beside the folder. Hard warm pool of lamp light on the folder, darkness all around. 40mm lens, overhead. Vertical 9:16. Photorealistic cinematic film still from a prestige true-crime docuseries. Shot on ARRI Alexa 35 with vintage anamorphic-look primes, framed vertical 9:16. Kodak Vision3 500T film emulation, fine organic grain, deep crushed blacks with detail held in the shadows, cold steel-teal shadows against warm sodium-amber practical lights, light volumetric haze, shallow depth of field, subtle halation on highlights. Real skin texture with pores and imperfections, real fabric creases, dust in the air. Restrained documentary realism, no glamour retouching.
```

**Motion / performance prompt:**

```
Overhead shot of a desk. The man's hands press the manila folder flat, pause for a beat, then lift the front cover open in one decisive, deliberate motion, revealing stacked documents and photographs inside. His fingers grip the edge of the cover firmly. Camera static with a very slight downward creep. Warm lamp pool, deep shadows, film grain.
```

**Negative prompt:**

```
text on folder, letters on label, extra hands, extra fingers, distorted fingers, paper morphing, cartoon, anime, illustration, painting, 3D render, CGI look, video-game look, plastic or waxy skin, airbrushed skin, doll eyes, dead eyes, uncanny smile, extra fingers, fused fingers, deformed hands, warped face, asymmetrical eyes, face morphing, identity drift, flickering textures, jittery motion, rubbery motion, over-sharpening, HDR halos, oversaturated colours, stock-photo look, corporate avatar, presenter looking into lens, watermark, logo, captions, subtitles, gibberish text, malformed letters, Hebrew text, real celebrity likeness, police badges or real insignia, real brand logos, weapons, blood, gore
```

## SHOT 05C — 05 THE INVESTIGATION

| | |
|---|---|
| דמויות | INVESTIGATOR (fingers only) |
| משך בעריכה | 1.5s (ליצור 5s ולחתוך) |
| סביבה | Inside the open folder: a polaroid of the empty barber chair, a printed screenshot of a generic vertical-video interface with a blurred thumbnail of a barber at work, a printout of a group chat full of notification bubbles (text blurred and unreadable), a paper clip. |
| תאורה | Warm lamp key, cold rim from the window. |
| קומפוזיציה | Extreme close-up, shallow focus plane across the polaroid. |
| עדשה | 100mm macro |
| תנועת מצלמה | Slow slide across the documents, left to right. |
| שפת גוף | A fingertip slides the polaroid out from the stack and taps it once. |
| Lip-sync | none |
| Pipeline | keyframe (gemini-3-pro-image) -> image-to-video (kling-3-pro, 5s generated, use the best 1.5s) |

**Keyframe prompt** (9:16, 2K):

```
An extreme macro close-up film still inside an open manila case folder: a polaroid photograph of an empty vintage barber chair in a dark barbershop, on top of a printed screenshot of a generic vertical-video app interface showing a blurred thumbnail of a barber at work, and a printout of a group chat overflowing with notification bubbles whose text is blurred and unreadable. A paper clip holds the stack. A man's fingertip rests on the edge of the polaroid. Warm lamp light with a cold rim from a window, razor-thin depth of field. 100mm macro. Vertical 9:16. Photorealistic cinematic film still from a prestige true-crime docuseries. Shot on ARRI Alexa 35 with vintage anamorphic-look primes, framed vertical 9:16. Kodak Vision3 500T film emulation, fine organic grain, deep crushed blacks with detail held in the shadows, cold steel-teal shadows against warm sodium-amber practical lights, light volumetric haze, shallow depth of field, subtle halation on highlights. Real skin texture with pores and imperfections, real fabric creases, dust in the air. Restrained documentary realism, no glamour retouching.
```

**Motion / performance prompt:**

```
Macro shot inside a case folder. The camera slides slowly left to right across the documents while a fingertip slides the polaroid of the empty barber chair out from the stack and taps it once, then rests. Paper texture and grain visible. Film grain, shallow focus.
```

**Negative prompt:**

```
readable text, real app logos, real faces, legible names, morphing paper, cartoon, anime, illustration, painting, 3D render, CGI look, video-game look, plastic or waxy skin, airbrushed skin, doll eyes, dead eyes, uncanny smile, extra fingers, fused fingers, deformed hands, warped face, asymmetrical eyes, face morphing, identity drift, flickering textures, jittery motion, rubbery motion, over-sharpening, HDR halos, oversaturated colours, stock-photo look, corporate avatar, presenter looking into lens, watermark, logo, captions, subtitles, gibberish text, malformed letters, Hebrew text, real celebrity likeness, police badges or real insignia, real brand logos, weapons, blood, gore
```

## SHOT 05D — 05 THE INVESTIGATION

| | |
|---|---|
| דמויות | INVESTIGATOR |
| משך בעריכה | 3.0s (ליצור 5s ולחתוך) |
| סביבה | Same office, wider: the board behind him, the desk lamp, a cold cup of coffee, blinds. |
| תאורה | He is lit only by the green lamp from below/side: the lower half of his face catches light, eyes hidden in shadow under the brow; strong venetian-blind stripes across the wall behind. |
| קומפוזיציה | Medium shot, low angle, subject centred, board blurred behind. |
| עדשה | 50mm, T1.8 |
| תנועת מצלמה | Slow push-in, ending on a medium close-up. |
| שפת גוף | Exhausted realisation: he leans back in his chair, slowly takes off his reading glasses, rubs the bridge of his nose, and stares at the board — a tiny shake of the head. |
| Lip-sync | none |
| Pipeline | keyframe (gemini-3-pro-image, INVESTIGATOR bible) -> image-to-video (kling-3-pro) |

**Keyframe prompt** (9:16, 2K):

```
A low-angle medium film still of the INVESTIGATOR: an Israeli man of about 50 with short salt-and-pepper hair, a tired lined face and a two-day stubble, white shirt with rolled-up sleeves, a loosened dark tie and reading glasses, sitting back in an old office chair. He is lit only by a green banker's desk lamp from the side and below: the lower half of his face catches warm light while his eyes stay in shadow under his brow. Behind him, out of focus, a cork board with red string and polaroids, and strong venetian-blind stripes across the wall. A cold cup of coffee on the desk. 50mm lens, low angle. Vertical 9:16. Photorealistic cinematic film still from a prestige true-crime docuseries. Shot on ARRI Alexa 35 with vintage anamorphic-look primes, framed vertical 9:16. Kodak Vision3 500T film emulation, fine organic grain, deep crushed blacks with detail held in the shadows, cold steel-teal shadows against warm sodium-amber practical lights, light volumetric haze, shallow depth of field, subtle halation on highlights. Real skin texture with pores and imperfections, real fabric creases, dust in the air. Restrained documentary realism, no glamour retouching.
```

**Motion / performance prompt:**

```
The investigator leans back in his chair, slowly takes off his reading glasses with one hand, rubs the bridge of his nose, then stares toward the board with a tiny shake of the head, and settles still. The camera pushes in slowly from a medium shot to a medium close-up. Lamp light from the side, eyes mostly in shadow. Natural, restrained motion. Film grain, docuseries look.
```

**Negative prompt:**

```
smiling, looking into lens, smoking, gun, police badge, uniform, cartoon, anime, illustration, painting, 3D render, CGI look, video-game look, plastic or waxy skin, airbrushed skin, doll eyes, dead eyes, uncanny smile, extra fingers, fused fingers, deformed hands, warped face, asymmetrical eyes, face morphing, identity drift, flickering textures, jittery motion, rubbery motion, over-sharpening, HDR halos, oversaturated colours, stock-photo look, corporate avatar, presenter looking into lens, watermark, logo, captions, subtitles, gibberish text, malformed letters, Hebrew text, real celebrity likeness, police badges or real insignia, real brand logos, weapons, blood, gore
```

## SHOT 06 — 06 THE TRUTH

| | |
|---|---|
| דמויות | — |
| משך | 5.0s |
| סביבה | Black screen. |
| תאורה | None. |
| קומפוזיציה | Full black. No text (the voice carries it). |
| עדשה | n/a |
| תנועת מצלמה | n/a |
| שפת גוף | n/a |
| Lip-sync | none |
| Pipeline | local: pure black 1080x1920 (ffmpeg). Optional: 0.3s single-frame flash of the empty chair at 36.6s (from 01A plate, 20% exposure) between the two lines. |

_שוט גרפי / מקומי — מופק ב-ffmpeg ללא עלות (ראה Pipeline)._

## SHOT 07A — 07 THE RETURN

| | |
|---|---|
| דמויות | PROP: THE CHAIR, PROP: THE CLIPPER, BIDUR (hand only, never the face) |
| משך בעריכה | 1.6s (ליצור 5s ולחתוך) |
| סביבה | The SAME barbershop as 01A, same angle, but alive: floor swept, mirrors clean, neon on in deep red, the chair cleaned and gleaming. |
| תאורה | The overhead lights slam on bank by bank from back to front (hard practical lights), red neon above the mirror, high contrast, still moody. |
| קומפוזיציה | Same symmetrical frame as 01A (match-cut), with a hand holding THE CLIPPER entering the foreground bottom-right, out of focus. |
| עדשה | 24mm |
| תנועת מצלמה | Static at first, then a short sharp push-in on the light hit. |
| שפת גוף | The hand raises the clipper into frame and its thumb flips it on. |
| Lip-sync | none |
| Pipeline | keyframe (gemini-3-pro-image, ref: 01A keyframe, same shop RE-LIT) -> image-to-video (kling-3-pro) |

**Keyframe prompt** (9:16, 2K):

```
A film still matching the exact symmetrical knee-height framing of the abandoned barbershop, but now brought back to life: the same vintage oxblood leather barber chair, cleaned and gleaming, at the centre; the checkerboard floor swept, the mirrors clean, a deep-red neon tube glowing above the mirror, bright overhead practical lights on. In the out-of-focus foreground bottom-right, a man's hand raises a black hair clipper with a gold blade. High contrast, moody, red and warm tones. 24mm lens. Vertical 9:16. Photorealistic cinematic film still from a prestige true-crime docuseries. Shot on ARRI Alexa 35 with vintage anamorphic-look primes, framed vertical 9:16. Kodak Vision3 500T film emulation, fine organic grain, deep crushed blacks with detail held in the shadows, cold steel-teal shadows against warm sodium-amber practical lights, light volumetric haze, shallow depth of field, subtle halation on highlights. Real skin texture with pores and imperfections, real fabric creases, dust in the air. Restrained documentary realism, no glamour retouching.
```

**Motion / performance prompt:**

```
The overhead lights of the barbershop slam on bank by bank, from the back of the room to the front, and the red neon above the mirror buzzes alive; at the same moment a hand in the foreground raises a black clipper with a gold blade and the thumb flips it on. The camera makes one short, sharp push-in on the light hit, then holds. High contrast, film grain.
```

**Negative prompt:**

```
visible face, full person, man in the chair, text, logo, sparks, explosion, cartoon, anime, illustration, painting, 3D render, CGI look, video-game look, plastic or waxy skin, airbrushed skin, doll eyes, dead eyes, uncanny smile, extra fingers, fused fingers, deformed hands, warped face, asymmetrical eyes, face morphing, identity drift, flickering textures, jittery motion, rubbery motion, over-sharpening, HDR halos, oversaturated colours, stock-photo look, corporate avatar, presenter looking into lens, watermark, logo, captions, subtitles, gibberish text, malformed letters, Hebrew text, real celebrity likeness, police badges or real insignia, real brand logos, weapons, blood, gore
```

## SHOT 07B — 07 THE RETURN

| | |
|---|---|
| דמויות | — |
| משך | 3.4s |
| סביבה | Title card over the re-lit shop plate. |
| תאורה | Plate darkened; title with subtle red glow. |
| קומפוזיציה | BARBER BIDUR centred in the upper-middle, WE'RE BACK beneath; safe from the bottom 20% (UI overlays on Reels/TikTok). |
| עדשה | n/a |
| תנועת מצלמה | 3% slow push on the plate. |
| שפת גוף | n/a |
| Lip-sync | none |
| Pipeline | local: graphics/title_barber_bidur.png composited over the last frame of 07A (slow 3% zoom, darkened 60%, light flicker), animated in ffmpeg (glitch-in + hold). Swap in the official BARBER BIDUR logo if the client supplies one. |

_שוט גרפי / מקומי — מופק ב-ffmpeg ללא עלות (ראה Pipeline)._

## SHOT 07C — 07 THE RETURN

| | |
|---|---|
| דמויות | — |
| משך | 1.0s |
| סביבה | Black card with small satire disclaimer. |
| תאורה | n/a |
| קומפוזיציה | Small text centred low. |
| עדשה | n/a |
| תנועת מצלמה | n/a |
| שפת גוף | n/a |
| Lip-sync | none |
| Pipeline | local: graphics/disclaimer.png (black card) |

_שוט גרפי / מקומי — מופק ב-ffmpeg ללא עלות (ראה Pipeline)._

## Voice-over — TTS inputs (eleven_v3)

| ID | דובר | Voice | התחלה | טקסט ל-TTS |
|---|---|---|---|---|
| VO-N1 | NARRATOR | Itamar - Israeli Hebrew Narrator (`l7Q9rbdCC6j3J5dNlOOg`) | 0:03.9 | [deep voice] [slowly] אחד העמודים המדוברים בתעשיית הַסַּפָּרוּת בישראל… [short pause] פשוט נעלם. |
| VO-W1 | W1 | Erez - Natural Israeli Hebrew (`AZzja2JCoYeMe9vDQBll`) | 0:09.0 | [tired] [sighs] אמרתי לו מההתחלה… [pause] אתה מדבר יותר מדי. |
| VO-W2 | W2 | Dorian - Expressive Young man (`PBHwEnXdzx0yfhIO2UCH`) | 0:14.0 | [chuckles] [nervous] כל פעם שהוא היה מעלה סרטון… הקבוצה של הַסַּפָּרִים הייתה מתפוצצת. |
| VO-W3 | W3 | Dalit - Natural Israeli Hebrew (`MEuFCMd6dNJqQaLoEa8r`) | 0:20.6 | [cautiously] [exhales] אני רק מקווה שאם הוא חוזר… [pause] הוא לא חוזר לדבר עליי. |
| VO-N2 | NARRATOR | Itamar - Israeli Hebrew Narrator (`l7Q9rbdCC6j3J5dNlOOg`) | 0:25.8 | [deep voice] במשך תקופה, כולם ניסו להבין… לאן הוא נעלם. |
| VO-N3 | NARRATOR | Itamar - Israeli Hebrew Narrator (`l7Q9rbdCC6j3J5dNlOOg`) | 0:30.6 | [deep voice] [slowly] אבל האמת… הייתה הרבה יותר פשוטה. |
| VO-N4 | NARRATOR | Itamar - Israeli Hebrew Narrator (`l7Q9rbdCC6j3J5dNlOOg`) | 0:34.5 | [deep voice] [softly] הוא מעולם לא נעלם. |
| VO-N5 | NARRATOR | Itamar - Israeli Hebrew Narrator (`l7Q9rbdCC6j3J5dNlOOg`) | 0:37.3 | [deep voice] [mischievously] הוא פשוט… אסף חומר. |
| VO-WH | WHISPER | Nimrod - Warm and Confident (`ZiofZHcEBTn5sRySe5h8`) | 0:41.7 | [whispers] [mischievously] סַפָּרִים יקרים… [short pause] התגעגעתם? |

## Sound effects (eleven_text_to_sound_v3)

| ID | @ | משך | Prompt |
|---|---|---|---|
| SFX-01 | 0:00.0 | 3.8s | Professional electric hair clipper buzzing steadily in an empty tiled room, close, then cutting off abruptly with a hard stop and no tail. |
| SFX-02 | 0:00.0 | 9.0s | Room tone of an empty abandoned shop at night, rain tapping on a glass window, very distant traffic, faint electrical hum. |
| SFX-03 | 0:03.6 | 1.0s | Fluorescent tube flicker, two quick electrical ticks and a buzz. |
| SFX-04 | 0:19.6 | 1.5s | A door closing softly at the far end of an office corridor, slight reverb. |
| SFX-05 | 0:27.5 | 2.0s | Thick paper case folder slapped down on a leather desk, then its cover flipped open, papers sliding. |
| SFX-06 | 0:34.0 | 1.2s | Cinematic reverse reverb swell sucking into sudden silence, trailer transition. |
| SFX-07 | 0:38.8 | 0.4s | Single crisp plastic click of a hair clipper power switch, very close. |
| SFX-08 | 0:39.0 | 3.0s | Huge cinematic trailer impact: deep sub boom with a metallic slam, followed by banks of fluorescent lights clunking on one after another, and a neon tube buzzing to life. |
| SFX-09 | 0:39.2 | 2.5s | Electric hair clipper switched on and roaring to life, close and aggressive, then sustaining. |

## Music (eleven_music_v2_5, instrumental)

**MUS-01** (0:03.7–0:34.0, 30.3s):

```
Instrumental dark true-crime documentary trailer score, 30 seconds. Starts with a low sub-bass drone and a sparse ticking clock-like percussion, a slow heartbeat pulse enters, then a tense cello and string ostinato builds from around 17 seconds, with distant metallic textures, rising steadily to a peak at 30 seconds and ending on a sudden cut-off. Minimal, cinematic, no melody hooks, no vocals.
```

**MUS-02** (0:39.0, 6.0s):

```
Instrumental single massive cinematic brass and sub-bass stab, then a dark low drone tail decaying over five seconds. No vocals.
```
