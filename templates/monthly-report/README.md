# Monthly Social Report — Template

תבנית HTML+Jinja2 + סקריפט רנדור ל-PDF המפיקה דוח אינסטגרם חודשי בסגנון Creative People מתוך `data.json`.

## קבצים

| קובץ | תפקיד |
|---|---|
| `template.html.j2` | תבנית Jinja2 — HTML מלא של 6 עמודים (RTL, 1920x1080) |
| `build_report.py` | קורא data.json → ממלא template → מרנדר PDF דרך Chrome headless |
| `extract_thumbs.py` | חותך thumbnails מצילום "Top content by views" |
| `README.md` | המסמך הזה |

## תלויות

```bash
pip install jinja2 playwright pillow numpy
# Chrome כבר מותקן ב-/Applications/Google Chrome.app/
```

## שימוש

```bash
# 1. הכן data.json (ראה סכמה למטה) בתיקיית הלקוח:
clients/<slug>/monthly-reports/<YYYY-MM>/data.json

# 2. (אופציונלי) חתוך thumbnails:
python3 templates/monthly-report/extract_thumbs.py \
    "clients/<slug>/monthly-reports/<YYYY-MM>/screenshots/top-content.jpg" \
    "clients/<slug>/monthly-reports/<YYYY-MM>/thumbs/" \
    --max 5

# 3. בנה PDF:
python3 templates/monthly-report/build_report.py \
    clients/<slug>/monthly-reports/<YYYY-MM>/
```

## סכמת data.json

```json
{
  "client": {
    "name": "שון חורובצקי",
    "platform": "אינסטגרם",
    "wordmark": "SHON · AI · CONTENT",
    "logo": "../../03-brand/logo.png",   /* אופציונלי. relative path מתיקיית הדוח. אם קיים — ידחק את ה-wordmark */
    "logo_invert": false,                /* אופציונלי. true אם הלוגו שחור על רקע שקוף ויש להפוך אותו ללבן בכריכה הכהה */
    "accent": "#4F46E5",
    "accent_deep": "#3730A3",
    "accent_mid": "#818CF8",
    "accent_soft": "#C7D2FE",
    "cover_dark1": "#1E1B4B",
    "cover_dark2": "#312E81"
  },
  "period": {
    "label": "אפריל–מאי 2026",
    "range": "26 אפריל – 23 מאי 2026",
    "days": 28
  },
  "totals": {
    "followers": "10,228",
    "followers_date": "23 מאי 2026"
  },
  "kpi": [
    {"label": "צפיות", "value": "766.5K", "delta": "30.4%", "dir": "dn", "note": "מהחודש הקודם"}
    /* dir: "dn" (ירידה) או "up" (עלייה). 4 פריטים */
  ],
  "views_source": {
    "title": "מקור הצפיות",
    "subtitle": "מתוך 766.5K צפיות החודש",
    "legend": ["ממי שלא עוקבים (86.5%)", "מעוקבים (13.5%)"],
    "from_non_followers_pct": 86.5,
    "from_followers_pct": 13.5
  },
  "demographics": {
    "age_chart": {
      "labels": ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"],
      "men":   [6.5, 27.4, 19.2, 9.6, 3.0, 1.1],
      "women": [1.1, 10.0, 10.5, 7.7, 2.6, 0.4]
    },
    "age_legend": [{"label": "25-34", "pct": "37.4%", "color": "#3730A3"}, ...],
    "gender":    [{"label": "גברים", "pct": "66.8%", "value": 66.8, "color": "#3730A3"}, ...],
    "cities":    [{"label": "תל אביב", "pct": "11.1%", "value": 11.1, "color": "#3730A3"}, ...],
    "countries": [{"label": "ישראל",  "pct": "89.1%", "value": 89.1, "color": "#3730A3"}, ...]
  },
  "top_posts": [
    {
      "thumb": "thumbs/post_1.jpg",
      "date_label": "חמישי · 7 במאי · 10:54",
      "headline": "10 סקילים לקלוד שהם must!",
      "views": "46.1K", "likes": "279", "comments": "1.2K", "shares": "150"
    }
    /* 3 פריטים */
  ],
  "insights": [
    "<strong>טקסט מודגש</strong> טקסט רגיל. אפשר HTML פנימי.",
    "..."
  ],
  "recommendations_col1": [
    {
      "title": "כותרת המלצה",
      "sub": "הסבר קצר.",
      "bullets": ["אופציה 1", "אופציה 2"]  /* אופציונלי */
    }
  ],
  "recommendations_col2": [
    {
      "title": "...",
      "sub": "...",
      "highlight": true  /* אופציונלי — מסמן את היעד החודשי באדום */
    }
  ]
}
```

## הערות עיצוב

- כל הצבעים מותאמים אישית לפי המותג של הלקוח דרך השדות `accent_*`.
- הפלטה משמשת גם בכריכה (קצוות לכריכה הכהה) וגם בגרפים.
- פונט עברי: Heebo. אנגלית: Inter. נטענים אוטומטית מ-Google Fonts.
- Charts: Chart.js 4.4 (CDN). תמיכת RTL מובנית.
- Page size: 1920x1080 px (16:9), 6 עמודים: Cover, Numbers, Demographics, Top Posts, Insights, Recommendations.

## איך להוסיף עמוד חדש

1. ערוך את `template.html.j2`, הוסף `<section class="page">...</section>`.
2. עדכן את הסכמה ב-`data.json` עם השדות הנדרשים.
3. תעד את השדות החדשים בריידמי הזה.
