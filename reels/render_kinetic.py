#!/usr/bin/env python3
"""
reels/render_kinetic.py
-----------------------
Rend un Reel cinétique plein écran (zéro look PowerPoint) à 30 fps avec :
- Effet sonore métallique brillant "DING!" (ampoule) + slice + whoosh + pop
- Voix-off IA québécoise (fr-CA-AntoineNeural) synchronisée mot à mot
- Export MP4 1080x1920 H.264 / AAC 48kHz -14 LUFS + planche aperçu multi-beats
"""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import random
import re
import struct
import subprocess
import tempfile
import wave
from pathlib import Path
from typing import Any

import edge_tts
from PIL import Image
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "reel_kinetic.html"
FPS = 30
WIDTH = 1080
HEIGHT = 1920
SR = 48000


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


async def synth_tts(text: str, out_mp3: Path, voice: str, rate: str) -> tuple[float, list[dict[str, Any]]]:
    comm = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    words: list[dict[str, Any]] = []
    with open(out_mp3, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                s = chunk["offset"] / 1e7
                d = chunk["duration"] / 1e7
                words.append({"text": chunk["text"], "start": round(s, 3), "end": round(s + d, 3)})
    return probe_duration(out_mp3), words


def group_captions(words: list[dict[str, Any]], max_words: int = 3, max_chars: int = 20) -> list[dict[str, Any]]:
    groups: list[dict[str, Any]] = []
    cur: list[dict[str, Any]] = []
    chars = 0
    for w in words:
        t = w["text"].strip()
        if not t:
            continue
        if cur and (len(cur) >= max_words or chars + len(t) + 1 > max_chars or w["start"] - cur[-1]["end"] > 0.30):
            groups.append({"start": cur[0]["start"], "end": cur[-1]["end"], "words": cur})
            cur, chars = [], 0
        cur.append(w)
        chars += len(t) + (1 if len(cur) > 1 else 0)
        if re.search(r"[.!?:;]$", t) and len(cur) >= 2:
            groups.append({"start": cur[0]["start"], "end": cur[-1]["end"], "words": cur})
            cur, chars = [], 0
    if cur:
        groups.append({"start": cur[0]["start"], "end": cur[-1]["end"], "words": cur})
    return groups


def render_sfx_wav(total_dur: float, events: list[tuple[float, str]], out_wav: Path) -> None:
    n_total = int(math.ceil(total_dur * SR))
    buf = [0.0] * n_total
    rng = random.Random(7)

    for t0, kind in events:
        idx0 = int(t0 * SR)
        if kind == "ding":
            # Crisp bright lightbulb "DING!" harmonic bell chime (1760Hz + 3520Hz + 5280Hz + 2637Hz shimmer)
            dur = 0.72
            n = int(dur * SR)
            for i in range(n):
                j = idx0 + i
                if j >= n_total:
                    break
                tt = i / SR
                attack = min(1.0, tt / 0.004)
                env1 = math.exp(-tt * 6.5) * attack
                env2 = math.exp(-tt * 14.0) * attack
                sig = (
                    0.55 * math.sin(2 * math.pi * 1760.0 * tt) * env1
                    + 0.25 * math.sin(2 * math.pi * 2637.02 * tt) * env1
                    + 0.22 * math.sin(2 * math.pi * 3520.0 * tt) * env2
                    + 0.12 * math.sin(2 * math.pi * 5280.0 * tt) * env2
                )
                buf[j] += sig * 0.42
        elif kind == "ding_soft":
            dur = 0.45
            n = int(dur * SR)
            for i in range(n):
                j = idx0 + i
                if j >= n_total:
                    break
                tt = i / SR
                env = math.exp(-tt * 9.5) * min(1.0, tt / 0.005)
                sig = 0.65 * math.sin(2 * math.pi * 1318.5 * tt) + 0.35 * math.sin(2 * math.pi * 2637.0 * tt)
                buf[j] += sig * env * 0.22
        elif kind == "whoosh":
            dur = 0.16
            n = int(dur * SR)
            lp = 0.0
            for i in range(n):
                j = idx0 + i
                if j >= n_total:
                    break
                p = i / n
                env = math.sin(math.pi * p) ** 1.5
                w = rng.uniform(-1.0, 1.0)
                lp += (0.06 + 0.18 * math.sin(math.pi * p)) * (w - lp)
                buf[j] += lp * env * 0.20
        elif kind == "slice":
            dur = 0.18
            n = int(dur * SR)
            prev = 0.0
            for i in range(n):
                j = idx0 + i
                if j >= n_total:
                    break
                p = i / n
                env = math.sin(math.pi * p) * math.exp(-p * 2.2)
                w = rng.uniform(-1.0, 1.0)
                hp = w - prev * 0.88
                prev = w
                # Metallic swish
                ring = math.sin(2 * math.pi * (900 + 1800 * p) * (i / SR)) * 0.25
                buf[j] += (hp * 0.18 + ring * 0.14) * env
        elif kind == "pop":
            dur = 0.075
            n = int(dur * SR)
            ph = 0.0
            for i in range(n):
                j = idx0 + i
                if j >= n_total:
                    break
                p = i / n
                env = math.exp(-p * 7.0) * math.sin(math.pi * min(1.0, p * 8.0))
                ph += 2 * math.pi * (460.0 + 420.0 * p) / SR
                buf[j] += math.sin(ph) * env * 0.18

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        raw = bytearray()
        for s in buf:
            raw.extend(struct.pack("<h", int(max(-0.96, min(0.96, s)) * 32767)))
        wf.writeframes(bytes(raw))


def mix_audio(beat_mp3s: list[tuple[Path, float]], total_dur: float, sfx_events: list[tuple[float, str]], work: Path, out_m4a: Path) -> None:
    sfx_wav = work / "sfx.wav"
    render_sfx_wav(total_dur, sfx_events, sfx_wav)

    cmd = ["ffmpeg", "-y", "-v", "error"]
    for mp3, _ in beat_mp3s:
        cmd += ["-i", str(mp3)]
    cmd += ["-i", str(sfx_wav)]

    sfx_idx = len(beat_mp3s)
    filters = []
    labels = []
    for i, (_, st) in enumerate(beat_mp3s):
        ms = int(round(st * 1000))
        lbl = f"b{i}"
        filters.append(f"[{i}:a]aresample={SR},aformat=channel_layouts=mono,adelay={ms}|{ms},apad=whole_dur={total_dur:.3f}[{lbl}]")
        labels.append(f"[{lbl}]")

    filters.append(f"[{sfx_idx}:a]aresample={SR},aformat=channel_layouts=mono,volume=0.95,apad=whole_dur={total_dur:.3f}[sfx]")
    all_in = "".join(labels) + "[sfx]"
    filters.append(
        f"{all_in}amix=inputs={len(beat_mp3s) + 1}:duration=first:normalize=0,"
        f"highpass=f=70,acompressor=threshold=-17dB:ratio=2.5:attack=8:release=110,"
        f"loudnorm=I=-14:TP=-1.5:LRA=8,aformat=channel_layouts=stereo[aout]"
    )
    cmd += ["-filter_complex", ";".join(filters), "-map", "[aout]", "-t", f"{total_dur:.3f}", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", str(out_m4a)]
    subprocess.run(cmd, check=True)


async def render(config_path: Path, out_dir: Path) -> None:
    spec = json.loads(config_path.read_text(encoding="utf-8"))
    rid = spec["id"]
    voice = spec.get("voice", "fr-CA-AntoineNeural")
    rate = spec.get("rate", "+16%")
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"\n⚡ Montage cinétique de {rid} ({spec['title']})...", flush=True)

    with tempfile.TemporaryDirectory(prefix=f"kin_{rid}_") as tmp:
        work = Path(tmp)
        beats_out = []
        beat_mp3s = []
        sfx_events: list[tuple[float, str]] = []
        cursor = 0.0
        n_beats = len(spec["beats"])

        for idx, b in enumerate(spec["beats"]):
            mp3 = work / f"beat_{idx}.mp3"
            dur, words = await synth_tts(b["narration"], mp3, voice, rate)
            # Tight snappy cuts (0.10s gap between beats, 0.50s tail on final CTA, min 2.15s on flashy hook)
            if idx == 0:
                b_dur = max(2.15, dur + 0.12)
            elif idx == n_beats - 1:
                b_dur = dur + 0.55
            else:
                b_dur = dur + 0.10

            st = round(cursor, 3)
            en = round(st + b_dur, 3)
            beat_mp3s.append((mp3, st))

            for ev in b.get("sfx", []):
                sfx_events.append((max(0.0, st + float(ev["at"])), ev["kind"]))

            beats_out.append({
                "visual": b["visual"],
                "bg": b["bg"],
                "hide_captions": b.get("hide_captions", False),
                "source": b.get("source", ""),
                "start": st,
                "end": en,
                "caption_groups": group_captions(words),
            })
            cursor = en

        total_dur = round(cursor, 3)
        total_frames = int(math.ceil(total_dur * FPS))
        print(f"  ⏱️  Durée totale : {total_dur:.2f}s ({total_frames} frames @ {FPS}fps, {n_beats} scènes)", flush=True)

        master_m4a = work / "master.m4a"
        mix_audio(beat_mp3s, total_dur, sfx_events, work, master_m4a)

        async with async_playwright() as p:
            browser = await p.chromium.launch(
                executable_path="/usr/bin/google-chrome",
                args=["--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage"],
            )
            page = await browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
            await page.goto(f"file://{TEMPLATE}")
            await page.wait_for_load_state("networkidle")
            await page.evaluate("(d) => window.initKineticReel(d)", {"id": rid, "beats": beats_out})

            # Save 8-panel preview contact sheet (2 rows x 4 cols)
            thumbs = []
            for bi, b in enumerate(beats_out):
                sample_t = b["start"] + (0.75 if bi == 0 else (b["end"] - b["start"]) * 0.72)
                await page.evaluate("(t) => window.setTime(t)", sample_t)
                shot = work / f"b_{bi}.png"
                await page.screenshot(path=str(shot), type="png")
                thumbs.append(Image.open(shot).resize((360, 640), Image.Resampling.LANCZOS))

            cols = 4
            rows = math.ceil(len(thumbs) / cols)
            sheet = Image.new("RGB", (360 * cols, 640 * rows), (13, 17, 34))
            for i, im in enumerate(thumbs):
                sheet.paste(im, ((i % cols) * 360, (i // cols) * 640))
            sheet_path = out_dir / f"{rid}_preview.png"
            sheet.save(sheet_path)
            print(f"  🖼️  Planche aperçu 8 scènes : {sheet_path}", flush=True)

            # Render full MP4
            out_mp4 = out_dir / f"{rid}.mp4"
            ffmpeg_cmd = [
                "ffmpeg", "-y", "-v", "error",
                "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(FPS), "-i", "-",
                "-i", str(master_m4a),
                "-map", "0:v:0", "-map", "1:a:0",
                "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                "-c:a", "copy", "-movflags", "+faststart", "-shortest",
                str(out_mp4),
            ]
            proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)
            assert proc.stdin is not None
            for fi in range(total_frames):
                await page.evaluate("(t) => window.setTime(t)", fi / FPS)
                jpg = await page.screenshot(type="jpeg", quality=94)
                proc.stdin.write(jpg)
                if (fi + 1) % 180 == 0 or fi == total_frames - 1:
                    print(f"  🎞️  Rendu : {int(round((fi + 1) / total_frames * 100))}% ({fi + 1}/{total_frames})", flush=True)
            proc.stdin.close()
            if proc.wait() != 0:
                raise RuntimeError("FFmpeg failed")
            await browser.close()

        mb = out_mp4.stat().st_size / (1024 * 1024)
        print(f"  ✅ Exporté : {out_mp4} ({mb:.2f} Mo)", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default=str(ROOT / "reel1_celiapp_kinetic.json"))
    parser.add_argument("--out-dir", default=str(ROOT / "output" / "launch"))
    args = parser.parse_args()
    asyncio.run(render(Path(args.config), Path(args.out_dir)))


if __name__ == "__main__":
    main()
