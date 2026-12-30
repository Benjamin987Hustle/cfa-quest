#!/usr/bin/env python3
"""
reels/generate_carousels.py
---------------------------
Génère les Carrousels Instagram 4:5 (1080x1350 PNG) dans le style "Système Surligneur"
avec export de chaque slide individuel + planche contact d'aperçu.

Usage:
  python3 reels/generate_carousels.py --config reels/carousels_launch.json
"""

from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path

from PIL import Image
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent
TEMPLATE_PATH = ROOT / "carousel_template.html"
DEFAULT_OUT = ROOT / "output" / "carousels"
WIDTH = 1080
HEIGHT = 1350


async def render_carousels(config_path: Path, out_root: Path, only: str | None = None) -> None:
    carousels = json.loads(config_path.read_text(encoding="utf-8"))
    if only:
        carousels = [c for c in carousels if c["id"] == only]
        if not carousels:
            raise SystemExit(f"Aucun carrousel trouvé avec id={only}")

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            args=["--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage"],
        )
        page = await browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
        await page.goto(f"file://{TEMPLATE_PATH}")
        await page.wait_for_load_state("networkidle")

        for car in carousels:
            cid = car["id"]
            cdir = out_root / cid
            cdir.mkdir(parents=True, exist_ok=True)
            slides = car["slides"]
            total = len(slides)
            print(f"\n🖼️  Carrousel {cid} ({total} slides 1080×1350)...", flush=True)

            thumbs = []
            for idx, slide in enumerate(slides):
                await page.evaluate("([s, i, t]) => window.renderSlide(s, i, t)", [slide, idx, total])
                out_png = cdir / f"slide_{idx + 1:02d}.png"
                await page.screenshot(path=str(out_png), type="png")
                thumbs.append(Image.open(out_png).resize((320, 400), Image.Resampling.LANCZOS))
                print(f"  ✅ {out_png.name}", flush=True)

            sheet = Image.new("RGB", (320 * len(thumbs), 400), (16, 20, 38))
            for i, im in enumerate(thumbs):
                sheet.paste(im, (i * 320, 0))
            sheet_path = out_root / f"{cid}_preview.png"
            sheet.save(sheet_path)
            print(f"  📸 Planche aperçu : {sheet_path}", flush=True)

        await browser.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Générateur Carrousels 4:5 — Système Surligneur")
    parser.add_argument("--config", default=str(ROOT / "carousels_launch.json"))
    parser.add_argument("--out-dir", default=str(DEFAULT_OUT))
    parser.add_argument("--only", default=None)
    args = parser.parse_args()
    asyncio.run(render_carousels(Path(args.config), Path(args.out_dir), args.only))


if __name__ == "__main__":
    main()
