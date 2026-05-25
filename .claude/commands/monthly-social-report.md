---
description: מפיק דוח אינסטגרם חודשי ב-PDF בסגנון Creative People מתוך צילומי מסך של Meta Business Suite. הצוות מעלה צילומים, ה-skill קורא אותם ב-vision, ממלא תבנית, ומפיק PDF מוכן ללקוח.
argument-hint: <client-slug> [report-month=YYYY-MM]
---

# /monthly-social-report <client-slug> [report-month]

קלט:
- `$1` = client-slug (תיקיית הלקוח תחת `clients/`)
- `$2` = חודש הדוח בפורמט `YYYY-MM` (אופציונלי — ברירת מחדל: החודש האחרון)

## פלט
- `clients/$1/monthly-reports/$2/data.json` — דאטה מובנה שחולץ מהצילומים
- `clients/$1/monthly-reports/$2/thumbs/post_*.jpg` — צלמיות הפוסטים המובילים
- `clients/$1/monthly-reports/$2/report.html` — דוח HTML מלא
- `clients/$1/monthly-reports/$2/report.pdf` — דוח PDF (1920x1080, 6 עמודים, RTL)

---

## תהליך

### שלב 1 — בדיקת קלטים
1. ודא שיש תיקייה `clients/$1/monthly-reports/$2/screenshots/` עם לפחות צילום אחד.
2. אם לא קיימת — צור אותה והודע לצוות לאיזה נתיב להעלות צילומים, ועצור.

### שלב 2 — Intake חכם של brand identity

מטרה: לקבל **שם לקוח**, **צבע אקסנט** (hex), **לוגו** (אופציונלי). מנסה לאתר אוטומטית. כל פרט שחסר — שואל את המשתמש עם **AskUserQuestion**.

#### 2a. שם לקוח + פלטפורמה
- אם קיים `clients/$1/CLIENT.md` → קרא משם.
- אחרת → שאל: "שם הלקוח שיופיע בכריכה?" + "פלטפורמה (אינסטגרם/טיקטוק/פייסבוק)?"

#### 2b. צבע אקסנט
**ראשית בדוק** אם קיים `clients/$1/03-brand/visual.md` — חלץ primary color hex.

**אם חסר**, שאל את המשתמש עם AskUserQuestion:
> "מאיפה לקחת את צבע המותג?"
> 1. **אתר הלקוח** — אזין URL ואני אחלץ את הצבע הדומיננטי
> 2. **דוח קודם** — תעלה PDF/PNG של דוח קיים ואני אחלץ את הצבע ב-Vision
> 3. **קוד hex ידני** — אזין hex ספציפי
> 4. **דיפולט** — אינדיגו (#4F46E5)

לפי הבחירה:
- **אתר**: השתמש ב-Playwright (`mcp__playwright__browser_navigate` + `browser_evaluate`) להפעלת JS שמחזיר את `getComputedStyle` של ה-CTA הראשי / לוגו / hero. או צלם screenshot והרץ `python3 -c "from PIL import Image; ..."` למצוא pixel דומיננטי.
- **דוח קודם**: בקש מהמשתמש לשים את הקובץ ב-`clients/$1/03-brand/reference.pdf` ואז קרא עם `Read` (Vision native) — זהה את הצבע הדומיננטי בכותרות / accents.
- **hex**: השתמש כפי שהוא.
- **דיפולט**: `#4F46E5`.

#### 2c. לוגו
**ראשית בדוק** אם קיים קובץ ב-`clients/$1/03-brand/logo.{png,jpg,svg,webp}` — השתמש בו.

**אם חסר**, שאל עם AskUserQuestion:
> "יש לוגו לדוח?"
> 1. **קובץ מקומי** — אזין נתיב, אני אעתיק ל-03-brand/logo.X
> 2. **URL להורדה** — אזין URL, אני אוריד ב-`curl`
> 3. **אתר הלקוח** — אנסה לאתר את הלוגו אוטומטית (Playwright + חיפוש `<img>` עם class/alt שמכיל "logo")
> 4. **בלי לוגו** — שימוש ב-wordmark טקסטואלי (3-4 מילים שתבחר/אבחר)

הלוגו יישמר ב-`clients/$1/03-brand/logo.<ext>` ובdata.json יופיע כ-`client.logo: "../../03-brand/logo.png"` (relative to monthly-reports/YYYY-MM/).

אם הלוגו על רקע כהה ייראה רע (שחור על כריכה כהה), הוסף `"logo_invert": true` ב-data.json — הוא יסונן ל-white.

#### 2d. חישוב פלטה
מתוך צבע אקסנט יחיד, חשב את הפלטה (5 גוונים):
- `accent` = הצבע המקורי
- `accent_deep` = HSL: lightness -15% (כהה יותר)
- `accent_mid` = HSL: lightness +18% (בהיר יותר)
- `accent_soft` = HSL: lightness +35% (כמעט פסטל)
- `cover_dark1`, `cover_dark2` = שני גוונים כהים מאוד (lightness ~10-15%) לכריכה

אפשר להשתמש ב-Python:
```python
import colorsys
def adjust(hex_color, dl):
    r,g,b = [int(hex_color[i:i+2],16)/255 for i in (1,3,5)]
    h,l,s = colorsys.rgb_to_hls(r,g,b)
    l = max(0, min(1, l+dl))
    r,g,b = colorsys.hls_to_rgb(h,l,s)
    return '#%02X%02X%02X' % (int(r*255), int(g*255), int(b*255))
```

### שלב 3 — חילוץ דאטה מצילומי המסך
לכל קובץ ב-`screenshots/`:
1. קרא את התמונה דרך כלי `Read` (תמונה - vision native).
2. זהה את סוג הצילום לפי תוכן:
   - **Performance overview** (Views, Reach, Interactions, Follows) → ארבעת ה-KPI.
   - **Demographics** (Followers, Age & gender, Top cities, Top countries) → 4 בלוקי דמוגרפיה.
   - **Top content by views** → רשימת פוסטים מובילים עם thumbnails ומספרים.
3. אם צילום אחד מכיל כמה סקציות (לדוגמא Performance+Demographics באותו עמוד) — חלץ הכל.

חשב שיעור גידול נטו: `follows - unfollows`.

לטווח התקופה: השתמש בכותרת התקופה שמופיעה בצילום (`April 26, 2026 - May 23, 2026`) → המר לעברית (`26 אפריל – 23 מאי 2026`) ולחישוב מספר ימים.

### שלב 4 — חיתוך thumbnails
אם יש צילום של **Top content by views**:
```bash
python3 templates/monthly-report/extract_thumbs.py <screenshot-path> clients/$1/monthly-reports/$2/thumbs/ --max 5
```
הסקריפט מזהה אוטומטית גבולות thumbnails לפי עמודות לבנות בין הקלפים.

### שלב 5 — כתיבת data.json
מלא את `clients/$1/monthly-reports/$2/data.json` לפי הסכמה שמתועדת ב-`templates/monthly-report/README.md`.

**טיפים חשובים:**
- אל תמציא נתון — אם משהו חסר בצילום, סמן בטקסט (`"לא נמצא"`) או דלג על המקטע.
- ההתפלגות גיל בצילום היא בגרף עמודות מקובץ לפי גיל+מגדר. תרגם את האחוזים בדיוק (לא להמציא).
- שלוש פסקאות הקטגוריה (cities, countries) — קח את ה-Top 4-5 בלבד, לא את כל הרשימה.
- צבעי הswatch בדמוגרפיה — השתמש בפלטה accent_deep → accent → accent_mid → accent_soft → אפור.

### שלב 6 — כתיבת תובנות והמלצות
זה החלק הסובייקטיבי. כתוב:
- **תובנות**: 4-6 נקודות. כל אחת מקשרת בין נתון אמיתי (אחוז/מספר ספציפי) לבין מסקנה אסטרטגית. הדגש 1-2 מילים חשובות עם `<strong>...</strong>`.
- **המלצות**: 6-8 נקודות בשתי עמודות, כל אחת עם title + sub (הסבר). ההמלצה האחרונה היא תמיד "יעד לחודש הבא" עם `"highlight": true`.

**עברית תקנית בלבד.** העבר את הטקסטים דרך `hebrew-content-writer` skill לליטוש סופי (אנטי-AI-slop, אנטי-em-dash, מילון תרגום מ-CLAUDE.md).

### שלב 7 — בנייה ורנדור
```bash
python3 templates/monthly-report/build_report.py clients/$1/monthly-reports/$2/
```
הסקריפט מרנדר HTML מ-Jinja + מפיק PDF דרך Chrome headless. זמן ריצה: ~10 שניות.

### שלב 8 — הצגה למשתמש
1. ציין את נתיב ה-PDF המלא.
2. הוסף סיכום של 3-5 מספרי המפתח.
3. שאל את המשתמש אם רוצה לערוך טקסט (תובנות/המלצות) או הצבעוניות — אם כן, ערוך data.json ורוץ build_report.py שוב.

---

## דוגמת קריאה

```
/monthly-social-report shon-digital 2026-05
```

מצב התיקייה לפני:
```
clients/shon-digital/monthly-reports/2026-05/
└── screenshots/
    ├── performance.jpg
    ├── top-content.jpg
    └── demographics.jpg
```

מצב אחרי:
```
clients/shon-digital/monthly-reports/2026-05/
├── screenshots/...
├── thumbs/
│   ├── post_1.jpg
│   ├── post_2.jpg
│   └── post_3.jpg
├── data.json
├── report.html
└── report.pdf  ← זה מה ששולחים ללקוח
```

---

## Self-check לפני סיום

- [ ] כל המספרים ב-data.json תואמים לצילומים (לא המצאה)
- [ ] thumbs/ כולל לפחות 3 קבצים תקינים
- [ ] התובנות וההמלצות נקיות מ-em-dashes ומהמילים האסורות
- [ ] שמות חודשים בעברית (אפריל, מאי) ולא Apr/May
- [ ] צבע האקסנט תואם לפלטת המותג
- [ ] PDF נפתח ב-6 עמודים בפורמט 1920x1080
