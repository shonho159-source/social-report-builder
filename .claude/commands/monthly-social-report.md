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

### שלב 2 — איתור פלטת מותג + שם לקוח
1. אם קיים `clients/$1/CLIENT.md` — קרא שם לקוח, כתובת אינסטגרם.
2. אם קיים `clients/$1/03-brand/visual.md` — קרא צבע מותג primary (hex).
3. אם חסר אחד מהפרטים — שאל את המשתמש: שם לקוח לכריכה, צבע אקסנט hex.

מתוך צבע אקסנט יחיד, חשב את הפלטה:
- `accent` = הצבע המקורי
- `accent_deep` = הצבע המקורי בערך 25% כהה יותר (HSL: lightness -15%)
- `accent_mid` = הצבע המקורי בערך 20% בהיר יותר
- `accent_soft` = הצבע המקורי בערך 70% בהיר יותר (כמעט פסטל)
- `cover_dark1`, `cover_dark2` = שני גוונים כהים מאוד של הצבע לכריכה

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
