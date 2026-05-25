---
description: מפעיל את הפייפליין השלם של אונבורדינג לקוח חדש - מקבל client-slug ומריץ 9 סוכנים ב-5 פאזות (1 sequential → 4 parallel → 1 sequential batch → 2 parallel → 1 sequential) ומחזיר דוח מלא בעברית בסגנון Creative People. תומך בפלג `--style=cp-house` להפקת דוח בסגנון הבית של Creative People (Jeremy 1:1 replica).
argument-hint: <client-slug> [--style=client-brand|cp-house]
---

# /onboard-client <client-slug> [--style=client-brand|cp-house]

קלט:
- `$1` = client-slug (תיקייה תחת `clients/`)
- `$2` (אופציונלי) = פלג סגנון:
  - `--style=client-brand` (ברירת מחדל) → דוח עם פלטה של צבעי הלקוח
  - `--style=cp-house` → דוח בסגנון הבית של Creative People (מונוכרום, סריף, Jeremy 1:1)

## בדיקת פלג הסגנון

לפני שמתחילים את הפייפליין, פרסר את `$@` לחיפוש `--style=cp-house`. אם נמצא → הגדר `STYLE=cp-house`. אחרת → `STYLE=client-brand`. העבר את הערך לסוכן `report-consolidator` ב-Phase 4.

## בדיקות מקדימות

1. ודא שקיים `clients/$1/00-intake/intake-form.pdf`. אם לא — STOP והודע למשתמש.
2. ודא שקיים `CLAUDE.md` בשורש הפרויקט.
3. בדוק שמותקנים: `yt-dlp`, `ffmpeg`, `whisper` (אם חסר — להציע התקנה).

## הפעלת הפייפליין

### Phase 1: Intake (sequential — חובה לפני המשך)

הפעל את הסוכן `intake-enricher` באמצעות Agent tool:
- prompt: *"עבד את הלקוח `$1`. הטופס שלו ב-`clients/$1/00-intake/intake-form.pdf`. צור את `clients/$1/CLIENT.md` עם שדה `niches:` מלא."*

המתן לסיום. ודא ש-`CLIENT.md` נוצר עם `niches:`.

### Phase 2: Deep Analysis (4 סוכנים במקביל)

הפעל **בקריאה אחת עם 4 בלוקי Agent** (לא ברצף):
1. `client-content-analyzer` — *"נתח את הסושיאל של `$1`. קלט: `CLIENT.md`. כתוב פלט ל-`clients/$1/02-analysis/client-social.md` + רשימה של 3 URLs ל-`client-top-videos.txt`. הפרד לפי נישות אם רב-נישה."*
2. `local-competitors-researcher` — *"מצא 3-5 מתחרים ישראלים בנישות של `$1`. קלט: `CLIENT.md`. כתוב ל-`clients/$1/02-analysis/local-competitors.md` + `local-top-videos.txt`. לכל פוסט-דוגמא — URL מלא."*
3. `global-competitors-researcher` — *"מצא 3-5 מתחרים גלובליים בנישות של `$1`. קלט: `CLIENT.md` (בדוק המלצה לאזור). כתוב ל-`clients/$1/02-analysis/global-competitors.md` + `global-top-videos.txt`."*
4. `trends-researcher` — *"מחקר טרנדים חודשיים + סאונדים לרילס לנישות של `$1`. קלט: `CLIENT.md`. כתוב ל-`clients/$1/02-analysis/trends.md`."*

המתן לסיום של כל 4.

ודא שנוצרו 3 קבצי `*-top-videos.txt`.

### Phase 2.5: Video Deep Analysis (sequential batch)

הפעל את `video-deep-analyzer`:
- prompt: *"נתח לעומק את 9 הוידאו של `$1`. URLs ב-3 קבצי `*-top-videos.txt`. תהליך: yt-dlp → ffmpeg → whisper → multimodal frame analysis. כתוב 9 קבצי MD ב-`clients/$1/02b-video-deep/<source>/`. דלג על וידאו מוגן."*

המתן לסיום. ייתכן זמן רב (10-25 דק') — להתריע למשתמש.

### Phase 3: Brand Identity (2 סוכנים במקביל)

הפעל **בקריאה אחת**:
1. `visual-identity-extractor` — *"חלץ זהות ויזואלית מהאתר וה-IG של `$1` (Playwright). כתוב ל-`clients/$1/03-brand/visual.md` + screenshots. זהה Brand Pattern אם קיים."*
2. `brand-voice-extractor` — *"חלץ טון וקופי של `$1` (אתר + 30 פוסטים). כתוב ל-`clients/$1/03-brand/voice.md`. הפעל hebrew-content-writer בסוף."*

המתן לסיום 2.

### Phase 4: Report Consolidation (sequential)

הפעל את `report-consolidator`:
- prompt: *"אחד את כל הקבצים של `$1` לדוח HTML+PDF סופי ב-`clients/$1/04-deliverables/`. **סגנון: `<STYLE>`** (client-brand או cp-house לפי הפלג). עברית תקנית מובטחת ע"י hebrew-content-writer. הפרדה לפי נישות אם רב-נישה. שילוב לינקים אמיתיים + 9 ניתוחי וידאו עומק. PDF עם margin 0, page-break rules מובנים, hyperlinks לחיצים."*

**אם `STYLE=client-brand`**: השתמש ב-`templates/report-template.html` עם צבעי המותג של הלקוח כאקסנט.
**אם `STYLE=cp-house`**: השתמש ב-`templates/report-template-cp-house.html` — מונוכרום, סריף, pill section headers, ללא צבעי לקוח.

המתן לסיום.

### סיום

1. הצג את הנתיב ל-`clients/$1/04-deliverables/report.html`
2. הרץ `open clients/$1/04-deliverables/report.html`
3. הרץ `open clients/$1/04-deliverables/report.pdf`
4. הצג סיכום מהפלט של report-consolidator

## הערות

- אם סוכן כלשהו נכשל — **עצור את הפייפליין** והודע באיזה Phase, מי הסוכן, ומה השגיאה
- שמור על הסדר: Phase 2 מחכה ל-Phase 1, Phase 2.5 מחכה ל-Phase 2, וכו'
- בכל phase עם parallel — שלח את כל ה-Agent calls באותה הודעה (לא ברצף)
- אם Phase 2.5 נכשל ברוב הוידאו — להתריע אבל להמשיך ל-Phase 3 (הדוח עדיין שווה)
