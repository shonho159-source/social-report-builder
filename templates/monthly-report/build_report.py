#!/usr/bin/env python3
"""
Build a monthly social media PDF report from a populated data.json.

Usage:
    python3 build_report.py <target_dir>

Where <target_dir> is something like clients/<slug>/monthly-reports/<YYYY-MM>/
and contains a `data.json` file matching the schema in README.md.

Outputs:
    <target_dir>/report.html
    <target_dir>/report.pdf
"""
import json
import sys
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent


def render_html(target_dir: Path) -> Path:
    data = json.loads((target_dir / "data.json").read_text(encoding="utf-8"))

    env = Environment(
        loader=FileSystemLoader(str(HERE)),
        autoescape=select_autoescape(default_for_string=False, default=False),
    )
    tmpl = env.get_template("template.html.j2")
    html = tmpl.render(**data)

    out = target_dir / "report.html"
    out.write_text(html, encoding="utf-8")
    return out


def render_pdf(html_path: Path, pdf_path: Path) -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        ctx = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            device_scale_factor=2,
        )
        page = ctx.new_page()
        page.goto(html_path.resolve().as_uri(), wait_until="networkidle")
        page.wait_for_function("window.__chartsReady === true", timeout=15000)
        page.wait_for_timeout(1500)
        page.pdf(
            path=str(pdf_path),
            width="1920px",
            height="1080px",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            prefer_css_page_size=True,
        )
        browser.close()


def main() -> int:
    if len(sys.argv) < 2:
        sys.exit("usage: build_report.py <target_dir>")
    target = Path(sys.argv[1]).resolve()
    if not (target / "data.json").exists():
        sys.exit(f"missing: {target / 'data.json'}")

    html = render_html(target)
    pdf = target / "report.pdf"
    render_pdf(html, pdf)
    print(f"OK: {pdf}  ({pdf.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
