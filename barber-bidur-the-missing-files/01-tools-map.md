# 01 · מפת הכלים הזמינים בפועל

בדיקה בוצעה ב-29.11.2026 בתוך סביבת העבודה. סימון ✅ = נבדק ועובד, ⛔ = נבדק ונחסם, ❌ = לא קיים.

## המסקנה בשורה אחת

**כל כלי ה-AI הדרושים (Veo, Kling, Runway, HeyGen, OmniHuman, Sync, ElevenLabs) זמינים דרך חיבור ה-ElevenLabs שכבר מחובר. אבל החשבון על תוכנית Free, ולכן יצירת וידאו חסומה.** תמונות, קול, אפקטים ומוזיקה עובדים. כל השאר (עריכה, גרפיקה, מיקס, רינדור) רץ מקומית בחינם.

## 1. חיבור ElevenLabs (MCP) — ✅ מחובר

| נתון | ערך |
|---|---|
| תוכנית | **free** |
| קרדיטים | 2,282 מתוך 10,000 נוצלו → **7,718 נותרו** (מתאפס חודשית) |
| Voice slots | 0/3 |
| Flow שנוצר לפרויקט | `barber-bidur-the-missing-files` (Flow ריק עם nodes של הערכת עלות בלבד, לא הופעל שום דבר) |

### מודלים זמינים דרך ElevenLabs, לפי יכולת

| יכולת | מודלים זמינים | סטטוס בתוכנית הנוכחית |
|---|---|---|
| **תמונות פוטוריאליסטיות** | Nano Banana Pro (`gemini-3-pro-image`), Seedream 5 Pro/5.5, FLUX 3, FLUX.2 Pro, GPT Image 2.x, Krea 3, Runway Gen-4 Image, Kling O1 Image, Ideogram | ✅ (הערכה: 818 קרדיטים לתמונה, Seedream 5 Pro) |
| **דמויות עקביות** | Nano Banana Pro (רפרנסים מרובים), FLUX.2 Pro (עד 5 רפרנסים), Kling Elements | ✅ תמונה / ⛔ וידאו |
| **Text-to-Video** | **Veo 3.1** / Fast / Lite, **Kling 3 Pro / 4.0 / O3**, **Runway Gen-4.5 / Gen-4 Turbo**, Seedance 2.x, Gemini Omni, MiniMax H3, Wan 2.6, LTX 2, FLUX 3 Video | ⛔ **"Video generation needs a paid plan"** |
| **Image-to-Video** | כל המודלים למעלה דרך `start_frame` / `end_frame` | ⛔ |
| **Lip Sync** | **OmniHuman 1.5**, **Sync Lipsync 3** / 2 Pro, **HeyGen Avatar 6** / 4, Creatify Aurora 2, MiniMax H3 Lip Sync, VEED, Kling 3 (native) | ⛔ (מסווג כ-video) |
| **עריכת וידאו ב-AI** | Runway Aleph 2, Kling 4 Edit, Seedance 2.5 Edit/Extend, LTX Retake | ⛔ |
| **Upscale** | Topaz Video Upscale v2, Topaz Image Upscale | ⛔ וידאו / ✅ תמונה |
| **TTS עברית** | `eleven_v3`, `eleven_v4` (תומכים בתגיות `[whispers]`, `[sighs]` ועוד) | ✅ (הערכה: 53 קרדיטים לשורה של כ-55 תווים) |
| **קולות עבריים** | 9 קולות ספרייה: Itamar (קריין), Nimrod, Erez, Dorian, EILAI, Dalit, Ronit, Danit | ✅ |
| **עיצוב קול חדש** | Voice Design (`eleven_ttv_v3`) | ✅ (בתשלום קרדיטים) |
| **אפקטים קוליים** | `eleven_text_to_sound_v3` | ✅ (הערכה: כ-100 קרדיטים לאפקט) |
| **מוזיקה** | `eleven_music_v2_5` (instrumental) | ✅ (הערכה: כ-900 קרדיטים לטרק) |
| **אפקטי קול** | Audio Effects (חדר, מרחק, טלפון), Voice Isolator, Voice Changer | ✅ |
| **הרכבה בענן** | Composition / Video Editor nodes | ✅ (אבל עדיף מקומי, ראה למטה) |

## 2. כלים מקומיים בקונטיינר — ✅ חינם

| כלי | גרסה | שימוש בפרויקט |
|---|---|---|
| **FFmpeg** | 6.1.1 (libx264, libfreetype, **libfribidi, libharfbuzz**, libass) | עריכה, גריידינג, גרעין, מיקס, loudness, רינדור סופי |
| **Python + Pillow (raqm)** | 3.13 | גרפיקה וטקסט עברי RTL תקין (כותרות, תווית CLASSIFIED, דיסקליימר, סלייטים) |
| **ImageMagick** | ✅ | בדיקות ו-contact sheets |
| **Node.js** | 22 | Remotion זמין דרך npm (4.0.547) אם נרצה מושן-גרפיקה מורכבת. **לא נדרש**, כי FFmpeg מכסה הכול |
| **Chromium / Playwright** | ✅ | לא נדרש |
| **פונטים** | Heebo, Frank Ruhl Libre, Oswald (OFL) | הורדו דרך npm (Google Fonts חסום ברשת) ונשמרו ב-`fonts/` |

## 3. מפתחות API ישירים — ❌ לא קיימים

| שירות | משתנה סביבה | סטטוס |
|---|---|---|
| fal.ai | `FAL_KEY` | ❌ |
| Replicate | `REPLICATE_API_TOKEN` | ❌ |
| Runway | `RUNWAY_API_KEY` | ❌ |
| HeyGen | `HEYGEN_API_KEY` | ❌ |
| Google (Veo / Gemini) | `GEMINI_API_KEY` | ❌ |
| ElevenLabs (REST) | `ELEVENLABS_API_KEY` | ❌. לא נדרש, החיבור עובד דרך MCP |

## 4. מה זה אומר

1. **אפשר להתחיל מיד** בכל מה שאינו וידאו: קולות, אפקטים, מוזיקה ו-keyframes. הקרדיטים החינמיים מספיקים לכל שכבת האודיו (כ-3,600 קרדיטים).
   ⚠️ **אבל** תוכנית Free של ElevenLabs היא לשימוש **לא-מסחרי** ודורשת קרדיט ל-ElevenLabs. טריילר לעמוד עסקי הוא שימוש מסחרי, ולכן גם את האודיו כדאי להפיק רק אחרי שדרוג.
2. **כדי להפיק וידאו** צריך אחת משתי אפשרויות (פירוט ב-`03-costs.md`):
   - **A (מומלץ):** שדרוג תוכנית ElevenLabs. הכול נשאר ב-Flow אחד, ואני מפעיל ישירות מכאן.
   - **B:** מפתח fal.ai בתשלום לפי שימוש, שיוזן כ-credential מאובטח ויתווסף ל-allowlist הרשת.
3. **כל העריכה, הגרפיקה, המיקס והרינדור** מתבצעים מקומית ב-FFmpeg ו-Python, בלי עלות ובשליטה מלאה.
