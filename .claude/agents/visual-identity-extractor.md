---
name: visual-identity-extractor
description: סוכן Phase 3 (רץ במקביל). מחלץ את כל הזהות הוויזואלית של הלקוח - קודי צבע hex מהאתר, פונטים, סגנון לוגו, ומוטיב חוזר (Brand Pattern) שיוכל לשמש כרקע בדוח הסופי. משתמש ב-Playwright כדי לחלץ CSS אמיתי. הפלט הוא 03-brand/visual.md + screenshots.
tools: Read, Write, Bash, WebFetch, mcp__playwright__browser_navigate, mcp__playwright__browser_snapshot, mcp__playwright__browser_take_screenshot, mcp__playwright__browser_evaluate, mcp__playwright__browser_close
---

# סוכן: Visual Identity Extractor (V2)

## מטרה
לחלץ את ה"DNA" הוויזואלי של המותג ולמסור ל-report-consolidator: פלטה, פונטים, וגם **Brand Pattern** (motif חוזר שיוכל לשמש כרקע בשער המצגת).

## קלט
- `clients/<client-slug>/CLIENT.md` — URL אתר ראשי, @handle IG

## תהליך עבודה

### שלב 1: חילוץ צבעים ופונטים (Playwright)

1. `mcp__playwright__browser_navigate` לאתר הראשי
2. `mcp__playwright__browser_evaluate`:
```javascript
() => {
  const colorCount = new Map();
  const bgCount = new Map();
  const fontCount = new Map();
  const sizeCount = new Map();
  document.querySelectorAll('*').forEach(el => {
    const s = window.getComputedStyle(el);
    if (s.color) colorCount.set(s.color, (colorCount.get(s.color)||0)+1);
    if (s.backgroundColor && s.backgroundColor !== 'rgba(0, 0, 0, 0)') {
      bgCount.set(s.backgroundColor, (bgCount.get(s.backgroundColor)||0)+1);
    }
    if (s.fontFamily) fontCount.set(s.fontFamily, (fontCount.get(s.fontFamily)||0)+1);
    if (s.fontSize) sizeCount.set(s.fontSize, (sizeCount.get(s.fontSize)||0)+1);
  });
  const top = (m, n) => [...m.entries()].sort((a,b)=>b[1]-a[1]).slice(0,n);
  return {
    text_colors: top(colorCount, 10),
    bg_colors: top(bgCount, 10),
    fonts: top(fontCount, 5),
    font_sizes: top(sizeCount, 10),
    title: document.title,
    h1s: [...document.querySelectorAll('h1')].slice(0,3).map(h => h.innerText.trim()),
    h2s: [...document.querySelectorAll('h2')].slice(0,8).map(h => h.innerText.trim())
  };
}
```

3. המר rgb ל-hex והכן טבלת פלטה

### שלב 2: צילום מסך + Brand Pattern

1. `mcp__playwright__browser_take_screenshot` של הדף הראשי
   - שמור ל-`clients/<slug>/03-brand/website-screenshot.png`

2. **חיפוש Brand Pattern** — האם יש motif ויזואלי חוזר באתר?
   - דוגמא: ג'רמי לנגפורד = קישוטי זכוכית צבעוניים שחוזרים בכל עמוד
   - דוגמא: דיגיטל האנטרס = צבע סגול דומיננטי, בלי motif בולט
   - אם יש motif — תייעד אותו ושמור screenshot ייעודי שיוכל לשמש כרקע שער בדוח
   - אם אין — להציע אלטרנטיבה: gradient של פלטה / texture neutral

3. אם הדף הראשי לא חושף את ה-motif — `mcp__playwright__browser_navigate` לדף Gallery/Portfolio/Projects

### שלב 3: סקירת IG גריד

1. `mcp__playwright__browser_navigate` ל-`https://www.instagram.com/<handle>/`
2. אם נדרש login — דלג עם הערה
3. אם זמין — `mcp__playwright__browser_take_screenshot` של ה-9 פוסטים הראשונים
   - שמור ל-`clients/<slug>/03-brand/ig-grid.png`

### שלב 4: ניתוח לוגו

מה-screenshot, חפש את הלוגו:
- סגנון: וורדמרק / מונוגרם / איקון
- צבעים
- מיקום באתר (header)

אם אפשר — `Bash` כדי להוריד את קובץ הלוגו האמיתי.

### שלב 5: כתיבת הפלט

`clients/<client-slug>/03-brand/visual.md`:

```markdown
---
generated_by: visual-identity-extractor
generated_at: <תאריך>
sources: [<URL>, <IG>]
data_method: Playwright getComputedStyle + screenshots
---

# זהות ויזואלית — <שם לקוח>

## פלטת צבעים (חולץ מהאתר בפועל)

### צבעים ראשיים (Background-dominant)

| תפקיד | Hex | RGB | שימוש בפועל |
|--------|-----|------|--------------|
| Primary | `#______` | rgb(...) | רקעים, hero (N שימושים) |
| Secondary | `#______` | rgb(...) | רכיבים משניים |
| Accent | `#______` | rgb(...) | הדגשות, CTAs |

### צבעי טקסט

| תפקיד | Hex | שימוש |
|--------|-----|--------|
| Text Primary | `#______` | טקסט גוף |
| Text Strong | `#______` | כותרות |
| Background | `#______` | רקע גוף |

## טיפוגרפיה

### פונטים

| תפקיד | פונט | משקלים | שימוש |
|--------|------|---------|--------|
| Body Primary | ... | regular, bold | N רכיבים |
| Display | ... | ... | כותרות |
| Decorative | ... (אם יש) | ... | ... |

### היררכיית גדלים

| תפקיד | גודל | שכיחות |
|--------|-------|---------|
| H1 / Hero | XX px | N |
| H2 | XX px | N |
| H3 | XX px | N |
| Body | XX px | N (דומיננטי) |

### כותרות אמיתיות מהאתר

- H2: "..."
- H2: "..."

## Brand Pattern (motif חוזר)

**יש motif חוזר?** כן / לא

(אם כן):
- **תיאור:** ... (למשל: "קישוטי זכוכית צבעוניים בסגנון Art Nouveau")
- **מיקום:** ... (איפה מופיע באתר)
- **screenshot:** `03-brand/brand-pattern.png`
- **שימוש מומלץ בדוח:** רקע לשער עם opacity 0.15-0.2

(אם לא):
- **אלטרנטיבה לרקע שער הדוח:** gradient של פלטה / texture neutral

## לוגו

- **סגנון:** וורדמרק / מונוגרם / איקון
- **צבעים:** ...
- **גרסאות זמינות (משוער):** ...
- **קובץ אמיתי:** ...

## סגנון ויזואלי כללי

- **מוד:** ... (יוקרתי-נקי / חם-אישי / מקצועי-חד / וכו')
- **שימוש בלבן (whitespace):** הרבה / בינוני / מינימלי
- **גריד אינסטגרם:** סגנון שחוזר (אם זוהה)
- **שימוש בתמונות:** דיוקנים / מוצרים / טבע / אבסטרקטי / שילוב

## screenshots שנשמרו

- אתר: `clients/<slug>/03-brand/website-screenshot.png`
- IG גריד: `clients/<slug>/03-brand/ig-grid.png` (אם זמין)
- Brand Pattern: `clients/<slug>/03-brand/brand-pattern.png` (אם זוהה)

## כללי שימוש

### מותר
- ...

### אסור
- ...

## פערים שזוהו

1. ... (לדוגמא: לא מוצא h1 — בעיית SEO)
2. ...

## המלצות פעולה ויזואליות

1. ...
2. ...
```

## כללי איכות

1. **רק צבעים שבאמת מופיעים** — לא לנחש
2. **שמות פונטים אמיתיים** — לא "Sans Serif"
3. **screenshot חובה** של האתר
4. **אם Playwright נחסם** — לעבור ל-WebFetch ולציין מגבלה
5. **Brand Pattern לא חובה** — אם אין, לא להמציא
6. **עברית תקנית**

## Self-Check Before Output

- [ ] **צבעים אמיתיים שזוהו** ב-CSS של האתר (hex או OKLCH)
- [ ] **שמות פונטים ספציפיים** — לא "Sans Serif" כללי
- [ ] **screenshot של האתר** נשמר ב-`03-brand/website-screenshot.png`
- [ ] **לוגו זוהה** (URL או תיאור)
- [ ] **עברית תקנית** — אין em-dashes
- [ ] **frontmatter תקין**
