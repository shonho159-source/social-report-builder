# Social Report Builder

מערכת אוטומטית להפקת דוחות אינסטגרם חודשיים בסגנון Creative People — מקבלת צילומי מסך מ-Meta Business Suite ומפיקה PDF בעיצוב מותאם אישית.

## Demo

צפו ב-[clients/shon-digital/monthly-reports/2026-05/report.pdf](clients/shon-digital/monthly-reports/2026-05/report.pdf) לדוגמת פלט. המקור: 3 צילומי מסך ב-[social screenshots/](social%20screenshots/). הרפרנס לסגנון: [דו״ח- גרמי.pdf](%D7%93%D7%95%E2%80%9D%D7%97-%20%D7%92%D7%A8%D7%9E%D7%99.pdf).

## איך זה עובד

```
[צילומי מסך מ-Meta] → Claude Vision → data.json → Jinja2 template → Chrome headless → PDF
```

1. **קלט:** הצוות מעלה 2-4 צילומי מסך מ-Meta Business Suite (Performance, Demographics, Top Content) לתיקייה של הלקוח.
2. **חילוץ:** Claude קורא את הצילומים בעין, מחלץ נתונים מספריים לקובץ JSON מובנה.
3. **ניתוח:** Claude כותב 4-6 תובנות ו-6-8 המלצות בעברית תקנית בהתבסס על הנתונים האמיתיים.
4. **רנדור:** סקריפט Python ממלא תבנית Jinja2 ושולח ל-Chrome headless שמפיק PDF 1920x1080 (16:9, 6 עמודים, RTL).

זמן ריצה: ~10 שניות לרנדור, ~2 דקות לכל התהליך כולל ניתוח.

## מבנה

```
templates/monthly-report/
├── template.html.j2       # תבנית Jinja2, 6 עמודי RTL עם Chart.js
├── build_report.py        # data.json → HTML → PDF
├── extract_thumbs.py      # זיהוי thumbnails אוטומטי מצילום Top Content
└── README.md              # סכמת data.json מלאה

.claude/commands/
└── monthly-social-report.md   # הקומנד שמפעיל את הכל
```

## דרישות

- Python 3.9+
- `pip install jinja2 playwright pillow numpy`
- Google Chrome מותקן (`/Applications/Google Chrome.app/`)
- Claude Code עם תמיכת Vision (לקריאת הצילומים)

## שימוש

תוך Claude Code:

```
/monthly-social-report <client-slug> <YYYY-MM>
```

או ישירות:

```bash
# אחרי שhכנת data.json:
python3 templates/monthly-report/build_report.py clients/<slug>/monthly-reports/<YYYY-MM>/

# לחיתוך thumbnails:
python3 templates/monthly-report/extract_thumbs.py \
  <screenshot-path> <output-dir> --max 5
```

ראו [templates/monthly-report/README.md](templates/monthly-report/README.md) לסכמת JSON מלאה.

## סגנון הדוח

הדוח עוקב אחרי סגנון הבית של סוכנות **Creative People**:

- **פורמט:** 1920x1080 (16:9 landscape)
- **טיפוגרפיה:** Heebo לעברית + Inter לאנגלית
- **Header:** "DIGITAL AGENCY" / "דוח נתונים" / "CREATIVE PEOPLE" בפס דק
- **כריכה:** מינימליסטית, גרדיאנט בצבע המותג, כותרת ענקית בצד ימין-תחתון
- **6 עמודים:** Cover, Numbers (4 KPIs + donut), Demographics (4 charts), Top Posts (3 thumbnails), Insights, Recommendations
- **צבעים:** פלטה מחושבת אוטומטית מצבע אקסנט יחיד של הלקוח

## הקשר רחב

ה-skill הזה הוא חלק ממערכת רחבה יותר של אוטומציה אצל **Creative People** — מערכת אונבורדינג ל-9 סוכני AI שמפיקה חבילת אסטרטגיה מלאה ללקוחות חדשים (ניתוח מתחרים, וידאו עומק, פרופיל מותגי, גאנט תוכן). הסקיל הזה מטפל בחלק של דוחות חודשיים חוזרים אחרי שהלקוח כבר במערכת. ראו [CLAUDE.md](CLAUDE.md) להקשר מלא.

## רישיון

MIT
