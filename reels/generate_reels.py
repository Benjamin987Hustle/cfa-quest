#!/usr/bin/env python3
"""
reels/generate_reels.py
-----------------------
Génère des Reels Instagram 9:16 (1080x1920, 30fps) dans le style "Système Surligneur"
avec voix-off IA française (edge-tts), sous-titres dynamiques synchronisés mot-à-mot,
surlignage jaune animé et sound design éditorial subtil.

Usage:
  python3 reels/generate_reels.py --config reels/scripts_pilot.json
  python3 reels/generate_reels.py --config reels/scripts_pilot.json --only reel_01_s2_plus50_moins50
"""

from __future__ import annotations

import argparse
import asyncio
import copy
import json
import math
import os
import random
import re
import struct
import subprocess
import tempfile
import unicodedata
import wave
from pathlib import Path
from typing import Any

import edge_tts
from PIL import Image
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent
TEMPLATE_PATH = ROOT / "template.html"
OUTPUT_DIR = ROOT / "output"

FPS = 30
WIDTH = 1080
HEIGHT = 1920
VOICE = "fr-CA-AntoineNeural"
VOICE_RATE = "+13%"
SCENE_GAP_SEC = 0.16
FINAL_TAIL_SEC = 0.55
SAMPLE_RATE = 48000


def strip_accents(s: str) -> str:
    return "".join(
        c for c in unicodedata.normalize("NFD", s.lower())
        if unicodedata.category(c) != "Mn"
    )


def probe_duration(media_path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(media_path),
        ],
        text=True,
    ).strip()
    return float(out)


async def synthesize_scene_tts(
    text: str, out_mp3: Path, voice: str = VOICE, rate: str = VOICE_RATE
) -> tuple[float, list[dict[str, Any]]]:
    comm = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    words: list[dict[str, Any]] = []
    with open(out_mp3, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                start = chunk["offset"] / 1e7
                dur = chunk["duration"] / 1e7
                words.append(
                    {
                        "text": chunk["text"],
                        "start": round(start, 3),
                        "end": round(start + dur, 3),
                    }
                )
    duration = probe_duration(out_mp3)
    return duration, words


def build_caption_groups(words: list[dict[str, Any]], max_words: int = 4, max_chars: int = 24) -> list[dict[str, Any]]:
    if not words:
        return []
    groups: list[dict[str, Any]] = []
    cur: list[dict[str, Any]] = []
    cur_chars = 0

    for w in words:
        wtxt = w["text"].strip()
        if not wtxt:
            continue
        add_len = len(wtxt) + (1 if cur else 0)
        should_break = False
        if cur and (len(cur) >= max_words or cur_chars + add_len > max_chars):
            should_break = True
        if cur and (w["start"] - cur[-1]["end"] > 0.35):
            should_break = True

        if should_break:
            groups.append(
                {
                    "start": cur[0]["start"],
                    "end": cur[-1]["end"],
                    "words": cur,
                }
            )
            cur = []
            cur_chars = 0

        cur.append(w)
        cur_chars += len(wtxt) + (1 if len(cur) > 1 else 0)

        # Break naturally after sentence-ending punctuation
        if re.search(r"[.!?:;]$", wtxt) and len(cur) >= 2:
            groups.append(
                {
                    "start": cur[0]["start"],
                    "end": cur[-1]["end"],
                    "words": cur,
                }
            )
            cur = []
            cur_chars = 0

    if cur:
        groups.append(
            {
                "start": cur[0]["start"],
                "end": cur[-1]["end"],
                "words": cur,
            }
        )
    return groups


def find_word_time(words: list[dict[str, Any]], trigger: str, fallback: float) -> float:
    if not trigger or not words:
        return fallback
    needle = strip_accents(trigger)
    for w in words:
        w_norm = strip_accents(re.sub(r"[^\w\-]", "", w["text"]))
        if w_norm == needle or w_norm.startswith(needle) or needle in w_norm:
            return max(0.15, round(w["start"] - 0.08, 3))
    return fallback


def generate_sfx_track(
    total_duration: float,
    events: list[tuple[float, str]],
    out_wav: Path,
) -> None:
    """Synthesize subtle, clean editorial SFX (whoosh, marker swipe, soft pop)."""
    num_samples = int(math.ceil(total_duration * SAMPLE_RATE))
    buf = [0.0] * num_samples
    rng = random.Random(42)

    for t_sec, kind in events:
        start_idx = int(t_sec * SAMPLE_RATE)
        if kind == "whoosh":
            dur = 0.18
            n = int(dur * SAMPLE_RATE)
            lp = 0.0
            for i in range(n):
                idx = start_idx + i
                if idx >= num_samples:
                    break
                p = i / n
                env = math.sin(math.pi * p) ** 1.6
                # Warm low-passed air noise
                white = rng.uniform(-1.0, 1.0)
                alpha = 0.04 + 0.12 * math.sin(math.pi * p)
                lp = lp + alpha * (white - lp)
                buf[idx] += lp * env * 0.16
        elif kind == "marker":
            dur = 0.24
            n = int(dur * SAMPLE_RATE)
            lp = 0.0
            prev = 0.0
            for i in range(n):
                idx = start_idx + i
                if idx >= num_samples:
                    break
                p = i / n
                env = math.sin(math.pi * p) ** 1.2
                white = rng.uniform(-1.0, 1.0)
                # Band-pass paper/felt highlighter texture
                lp = lp + 0.22 * (white - lp)
                hp = lp - prev * 0.85
                prev = lp
                buf[idx] += hp * env * 0.13
        elif kind == "pop":
            dur = 0.075
            n = int(dur * SAMPLE_RATE)
            phase = 0.0
            for i in range(n):
                idx = start_idx + i
                if idx >= num_samples:
                    break
                p = i / n
                env = math.exp(-p * 6.5) * math.sin(math.pi * min(1.0, p * 8.0))
                freq = 420.0 + 360.0 * p
                phase += 2.0 * math.pi * freq / SAMPLE_RATE
                buf[idx] += math.sin(phase) * env * 0.11

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        frames = bytearray()
        for s in buf:
            clamped = max(-0.95, min(0.95, s))
            frames.extend(struct.pack("<h", int(clamped * 32767)))
        wf.writeframes(bytes(frames))


def build_master_audio(
    scene_mp3s: list[tuple[Path, float]],
    total_duration: float,
    sfx_events: list[tuple[float, str]],
    work_dir: Path,
    out_audio: Path,
) -> None:
    """Assemble scene voiceovers at exact timestamps + mix subtle SFX + loudnorm."""
    sfx_wav = work_dir / "sfx.wav"
    generate_sfx_track(total_duration, sfx_events, sfx_wav)

    cmd = ["ffmpeg", "-y", "-v", "error"]
    for mp3, _ in scene_mp3s:
        cmd += ["-i", str(mp3)]
    cmd += ["-i", str(sfx_wav)]

    sfx_input_idx = len(scene_mp3s)
    filters = []
    mix_labels = []
    for i, (_, start_sec) in enumerate(scene_mp3s):
        delay_ms = int(round(start_sec * 1000))
        lbl = f"v{i}"
        filters.append(
            f"[{i}:a]aresample={SAMPLE_RATE},aformat=channel_layouts=mono,"
            f"adelay={delay_ms}|{delay_ms},apad=whole_dur={total_duration:.3f}[{lbl}]"
        )
        mix_labels.append(f"[{lbl}]")

    filters.append(
        f"[{sfx_input_idx}:a]aresample={SAMPLE_RATE},aformat=channel_layouts=mono,"
        f"volume=0.85,apad=whole_dur={total_duration:.3f}[sfx]"
    )
    all_inputs = "".join(mix_labels) + "[sfx]"
    n_mix = len(scene_mp3s) + 1
    filters.append(
        f"{all_inputs}amix=inputs={n_mix}:duration=first:normalize=0,"
        f"highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=120,"
        f"loudnorm=I=-14:TP=-1.5:LRA=9,aformat=channel_layouts=stereo[aout]"
    )

    cmd += [
        "-filter_complex", ";".join(filters),
        "-map", "[aout]",
        "-t", f"{total_duration:.3f}",
        "-ar", "48000",
        "-c:a", "aac",
        "-b:a", "192k",
        str(out_audio),
    ]
    subprocess.run(cmd, check=True)


async def render_reel(reel_spec: dict[str, Any], browser_page: Any) -> Path:
    reel_id = reel_spec["id"]
    print(f"\n🎬 Montage de {reel_id} ({reel_spec['title']})...", flush=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix=f"reel_{reel_id}_") as tmp:
        work_dir = Path(tmp)
        scenes_out: list[dict[str, Any]] = []
        scene_mp3s: list[tuple[Path, float]] = []
        sfx_events: list[tuple[float, str]] = []

        cursor = 0.0
        n_scenes = len(reel_spec["scenes"])

        for idx, raw_scene in enumerate(reel_spec["scenes"]):
            scene = copy.deepcopy(raw_scene)
            mp3_path = work_dir / f"scene_{idx}.mp3"
            dur, words = await synthesize_scene_tts(scene["narration"], mp3_path)

            # Add subtle breathing pause after scene
            pad = FINAL_TAIL_SEC if idx == n_scenes - 1 else SCENE_GAP_SEC
            scene_start = round(cursor, 3)
            scene_dur = round(dur + pad, 3)
            scene_end = round(scene_start + scene_dur, 3)

            scene_mp3s.append((mp3_path, scene_start))
            if idx > 0:
                sfx_events.append((max(0.0, scene_start - 0.04), "whoosh"))

            # Resolve highlight trigger times
            hl_times: list[float] = []
            triggers = scene.get("highlight_triggers", [])
            for h_i, trig in enumerate(triggers):
                t_hl = find_word_time(words, trig, fallback=0.30 + h_i * 0.45)
                if idx == 0 and h_i == 0:
                    # Hook scene: yellow highlight must hit fast (< 0.75s) for scroll-stop impact
                    t_hl = min(t_hl, 0.75)
                hl_times.append(t_hl)
                sfx_events.append((scene_start + t_hl, "marker"))
            if not hl_times:
                t_def = 0.25 if idx == 0 else 0.40
                hl_times = [t_def]
                sfx_events.append((scene_start + t_def, "marker"))

            # Resolve visual component item trigger times
            vis = scene.get("visual")
            if vis:
                if vis.get("type") == "callout" and "trigger_word" in vis:
                    dly = find_word_time(words, vis["trigger_word"], fallback=0.45)
                    vis["delay"] = dly
                    sfx_events.append((scene_start + dly, "pop"))
                elif vis.get("type") == "cards":
                    for ci, item in enumerate(vis.get("items", [])):
                        dly = find_word_time(words, item.get("trigger_word", ""), fallback=0.35 + ci * 0.7)
                        item["delay"] = dly
                        sfx_events.append((scene_start + dly, "pop"))
                elif vis.get("type") == "metric_steps":
                    for si, st in enumerate(vis.get("steps", [])):
                        dly = find_word_time(words, st.get("trigger_word", ""), fallback=0.35 + si * 0.9)
                        st["delay"] = dly
                        sfx_events.append((scene_start + dly, "pop"))
                elif vis.get("type") == "formula_compare":
                    for ri, rw in enumerate(vis.get("rows", [])):
                        dly = find_word_time(words, rw.get("trigger_word", ""), fallback=0.4 + ri * 0.9)
                        rw["delay"] = dly
                        sfx_events.append((scene_start + dly, "pop"))
                elif vis.get("type") == "pain_table":
                    for ri, rw in enumerate(vis.get("rows", [])):
                        if "trigger_word" in rw:
                            dly = find_word_time(words, rw["trigger_word"], fallback=0.4 + ri * 0.5)
                            rw["delay"] = dly
                            sfx_events.append((scene_start + dly, "pop"))
                elif vis.get("type") == "equation_flow":
                    for ri, rw in enumerate(vis.get("rows", [])):
                        dly = find_word_time(words, rw.get("trigger_word", ""), fallback=0.35 + ri * 0.75)
                        rw["delay"] = dly
                        sfx_events.append((scene_start + dly, "pop"))
                elif vis.get("type") == "timeline":
                    for ti, item in enumerate(vis.get("items", [])):
                        dly = find_word_time(words, item.get("trigger_word", ""), fallback=0.35 + ti * 0.75)
                        item["delay"] = dly
                        sfx_events.append((scene_start + dly, "pop"))

            scene["start"] = scene_start
            scene["end"] = scene_end
            scene["highlight_times"] = hl_times
            scene["caption_groups"] = build_caption_groups(words)
            scenes_out.append(scene)
            cursor = scene_end

        total_duration = round(cursor, 3)
        total_frames = int(math.ceil(total_duration * FPS))
        print(f"  ⏱️  Durée totale : {total_duration:.2f}s ({total_frames} frames @ {FPS}fps)", flush=True)

        # Build mastered audio
        master_audio = work_dir / "master_audio.m4a"
        build_master_audio(scene_mp3s, total_duration, sfx_events, work_dir, master_audio)

        # Initialize template in Chromium
        reel_payload = {
            "id": reel_id,
            "title": reel_spec["title"],
            "scenes": scenes_out,
        }
        await browser_page.goto(f"file://{TEMPLATE_PATH}")
        await browser_page.wait_for_load_state("networkidle")
        await browser_page.evaluate("(data) => window.initReel(data)", reel_payload)

        # Capture contact sheet keyframes (peak moment of each scene, ~90% through scene)
        preview_imgs = []
        for s_idx, s in enumerate(scenes_out):
            sample_t = s["start"] + (s["end"] - s["start"]) * 0.90
            await browser_page.evaluate("(t) => window.setTime(t)", sample_t)
            shot_path = work_dir / f"key_{s_idx}.png"
            await browser_page.screenshot(path=str(shot_path), type="png")
            preview_imgs.append(Image.open(shot_path).resize((360, 640), Image.Resampling.LANCZOS))

        sheet = Image.new("RGB", (360 * len(preview_imgs), 640), (16, 20, 38))
        for i, im in enumerate(preview_imgs):
            sheet.paste(im, (i * 360, 0))
        sheet_path = OUTPUT_DIR / f"{reel_id}_preview.png"
        sheet.save(sheet_path)
        print(f"  🖼️  Contact sheet sauvegardée : {sheet_path.name}", flush=True)

        # Stream JPEG frames directly to FFmpeg and mux with mastered audio
        out_mp4 = OUTPUT_DIR / f"{reel_id}.mp4"
        ffmpeg_cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-f", "image2pipe",
            "-vcodec", "mjpeg",
            "-r", str(FPS),
            "-i", "-",
            "-i", str(master_audio),
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-c:v", "libx264",
            "-preset", "medium",
            "-crf", "18",
            "-pix_fmt", "yuv420p",
            "-c:a", "copy",
            "-movflags", "+faststart",
            "-shortest",
            str(out_mp4),
        ]
        proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)
        assert proc.stdin is not None

        for frame_idx in range(total_frames):
            t = frame_idx / FPS
            await browser_page.evaluate("(t) => window.setTime(t)", t)
            jpg_bytes = await browser_page.screenshot(type="jpeg", quality=94)
            proc.stdin.write(jpg_bytes)
            if (frame_idx + 1) % 180 == 0 or frame_idx == total_frames - 1:
                pct = int(round((frame_idx + 1) / total_frames * 100))
                print(f"  🎞️  Rendu vidéo : {pct}% ({frame_idx + 1}/{total_frames})", flush=True)

        proc.stdin.close()
        ret = proc.wait()
        if ret != 0:
            raise RuntimeError(f"FFmpeg exited with code {ret}")

        size_mb = out_mp4.stat().st_size / (1024 * 1024)
        print(f"  ✅ Exporté : {out_mp4} ({size_mb:.2f} Mo)", flush=True)
        return out_mp4


async def async_main() -> None:
    global VOICE, VOICE_RATE, OUTPUT_DIR
    parser = argparse.ArgumentParser(description="Générateur Reels — Système Surligneur")
    parser.add_argument("--config", default=str(ROOT / "scripts_launch.json"), help="Fichier JSON des storyboards")
    parser.add_argument("--only", default=None, help="Générer uniquement un Reel spécifique par ID")
    parser.add_argument("--voice", default=VOICE, help="Voix edge-tts (ex: fr-CA-AntoineNeural)")
    parser.add_argument("--rate", default=VOICE_RATE, help="Débit vocal (ex: +10%)")
    parser.add_argument("--out-dir", default=str(OUTPUT_DIR), help="Dossier de sortie")
    args = parser.parse_args()

    VOICE = args.voice
    VOICE_RATE = args.rate
    OUTPUT_DIR = Path(args.out_dir)

    reels = json.loads(Path(args.config).read_text(encoding="utf-8"))
    if args.only:
        reels = [r for r in reels if r["id"] == args.only]
        if not reels:
            raise SystemExit(f"Aucun Reel trouvé avec id={args.only}")

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            args=["--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage"],
        )
        page = await browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
        for reel in reels:
            await render_reel(reel, page)
        await browser.close()


if __name__ == "__main__":
    asyncio.run(async_main())
