# BARBER BIDUR — THE MISSING FILES

טריילר קאמבק קולנועי בסגנון דוקו-פשע עם טוויסט סאטירי. 1080×1920, 45 שניות. מופק כולו ב-AI.

## תוצרים, שלב ראשון

| # | מסמך | תוכן |
|---|---|---|
| 1 | [01-tools-map.md](01-tools-map.md) | מפת הכלים הזמינים **בפועל** (נבדק) |
| 2 | [02-pipeline.md](02-pipeline.md) | תהליך ההפקה המומלץ + השינויים בתוכנית |
| 3 | [03-costs.md](03-costs.md) | עלויות (חלקן נמדדו) ודרישות API |
| 4 | [04-storyboard.md](04-storyboard.md) | Storyboard מלא, מתוזמן לעשירית שנייה |
| 5 | [05-prompts.md](05-prompts.md) | פרומפטים מוכנים לכל שוט, קול, אפקט ומוזיקה |
| 6 | [06-voiceover-script.md](06-voiceover-script.md) | תסריט קריינות מחולק לדמויות |
| 7 | [07-workplan.md](07-workplan.md) | תוכנית עבודה + צ'קליסט QA |
| + | [character-bible.md](character-bible.md) | Character Bible + אביזרים קבועים |

## נכסים שכבר הופקו (מקומית, ללא עלות)

| קובץ | מה זה |
|---|---|
| `animatic/animatic.mp4` | אנימטיק מתוזמן של 45 שניות: סלייט לכל שוט, טקסט הקריינות וטיימקוד |
| `animatic/slates/*.png` | סלייט Storyboard לכל שוט |
| `graphics/title_barber_bidur.png` | כותרת סיום BARBER BIDUR / WE'RE BACK (שקופה) |
| `graphics/classified_label.png` | תווית התיק `BARBER BIDUR / CLASSIFIED` להדבקה על 05B |
| `graphics/disclaimer.png` | כרטיס דיסקליימר סאטירה בעברית |

## מבנה

```
prompts/shots.json   ← מקור האמת היחיד: שוטים, תזמונים, פרומפטים, קולות, SFX, מוזיקה
tools/build_previs.py  → graphics/ + animatic/
tools/build_docs.py    → 04-storyboard.md + 05-prompts.md
tools/assemble.py      → output/<final>.mp4  (משתמש בסלייטים/שקט לכל נכס שעוד חסר)
assets/keyframes|clips|audio/   ← לכאן נכנסים הנכסים שיופקו
fonts/   Heebo · Frank Ruhl Libre · Oswald (SIL OFL, ראה fonts/OFL.txt)
```

```bash
python3 tools/build_previs.py   # גרפיקה + אנימטיק
python3 tools/build_docs.py     # מסמכי storyboard/prompts
python3 tools/assemble.py       # הרכבה סופית (כולל גריד, גרעין, מיקס, -14 LUFS)
```

## Flow ב-ElevenLabs

`barber-bidur-the-missing-files`: נוצר לצורך הערכות עלות בלבד. שום יצירה לא הופעלה ושום קרדיט לא נוצל.

> כל הדמויות והעדויות בפרויקט בדיוניות ומבוימות. אין לרמוז על פשע אמיתי או להציג טענות נגד אנשים אמיתיים.
