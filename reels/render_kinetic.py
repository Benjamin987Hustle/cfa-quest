#!/usr/bin/env python3
"""
reels/render_kinetic.py
-----------------------
Rend un Reel cinétique plein écran (zéro look PowerPoint) à 30 fps avec :
- Traitement vocal "Micro Podcast" (EQ chaleur + anti-nasal + présence + de-esser)
- Tapis musical éditorial lo-fi / fintech 112 BPM discret sous la voix (-21 dB)
- Effet sonore métallique brillant "DING!" (ampoule) + slice + whoosh + pop
- Voix-off IA synchronisée mot à mot + export MP4 1080x1920 H.264 / AAC 48kHz -14 LUFS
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


async def synth_tts(
    text: str, out_mp3: Path, voice: str, rate: str, pitch: str = "-1Hz"
) -> tuple[float, list[dict[str, Any]]]:
    comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary")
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


def render_backing_music_wav(total_dur: float, out_wav: Path) -> None:
    """
    Synthesize a warm, clean, editorial fintech lo-fi beat at 112 BPM:
    - Warm Rhodes electric piano chords (Cm9 -> AbMaj7 -> EbMaj7 -> Bb6)
    - Soft warm sub-bass pulse
    - Subtle muted lo-fi kick & brushed shaker
    Clean low-pass polish so it sits smoothly under voiceover without competing.
    """
    n_total = int(math.ceil(total_dur * SR))
    buf = [0.0] * n_total
    bpm = 112.0
    beat_sec = 60.0 / bpm
    bar_sec = beat_sec * 4.0

    # Warm jazz/fintech chord progression (frequencies in Hz)
    chords = [
        ([261.63, 311.13, 392.00, 466.16, 587.33], 65.41),   # Cm9 (bass C2)
        ([207.65, 261.63, 311.13, 392.00, 466.16], 51.91),   # AbMaj7 (bass Ab1)
        ([233.08, 311.13, 392.00, 466.16, 587.33], 77.78),   # EbMaj7 (bass Eb2)
        ([233.08, 293.66, 349.23, 392.00, 523.25], 58.27),   # Bb6 (bass Bb1)
    ]

    num_bars = int(math.ceil(total_dur / bar_sec)) + 1
    rng = random.Random(108)

    # 1. Warm Rhodes pads + gentle rhythmic pulse on beats 1 and 2.5
    for bar in range(num_bars):
        notes, bass_f = chords[bar % len(chords)]
        bar_t0 = bar * bar_sec

        # Two warm chord hits per bar (beat 0 and beat 2.5 syncopated lo-fi bounce)
        for offset_beats, hit_dur_beats, gain in [(0.0, 2.6, 0.085), (2.5, 1.6, 0.055)]:
            t_start = bar_t0 + offset_beats * beat_sec
            hit_dur = hit_dur_beats * beat_sec
            i0 = int(t_start * SR)
            n = int(hit_dur * SR)
            for i in range(n):
                j = i0 + i
                if j >= n_total:
                    break
                tt = i / SR
                env = min(1.0, tt / 0.025) * math.exp(-tt * 1.45)
                val = 0.0
                for f in notes:
                    # Soft Rhodes tone (fundamental + gentle 2nd harmonic)
                    val += math.sin(2.0 * math.pi * f * tt) + 0.14 * math.sin(4.0 * math.pi * f * tt) * math.exp(-tt * 4.0)
                buf[j] += (val / len(notes)) * env * gain

        # Soft warm sub-bass on beat 0 and beat 2
        for offset_beats, gain in [(0.0, 0.09), (2.0, 0.065)]:
            t_start = bar_t0 + offset_beats * beat_sec
            i0 = int(t_start * SR)
            n = int(beat_sec * 1.8 * SR)
            for i in range(n):
                j = i0 + i
                if j >= n_total:
                    break
                tt = i / SR
                env = min(1.0, tt / 0.018) * math.exp(-tt * 2.2)
                buf[j] += (math.sin(2.0 * math.pi * bass_f * tt) + 0.25 * math.sin(4.0 * math.pi * bass_f * tt)) * env * gain

        # Muted lo-fi kick on beats 0 and 2.5
        for offset_beats in [0.0, 2.5]:
            t_start = bar_t0 + offset_beats * beat_sec
            i0 = int(t_start * SR)
            n = int(0.11 * SR)
            ph = 0.0
            for i in range(n):
                j = i0 + i
                if j >= n_total:
                    break
                p = i / n
                env = math.exp(-p * 6.5) * min(1.0, p * 25.0)
                freq = 115.0 * math.exp(-p * 4.2) + 42.0
                ph += 2.0 * math.pi * freq / SR
                buf[j] += math.sin(ph) * env * 0.13

        # Ultra-light brushed shaker on off-beats (0.5, 1.5, 2.5, 3.5)
        for offset_beats in [0.5, 1.5, 2.5, 3.5]:
            t_start = bar_t0 + offset_beats * beat_sec
            i0 = int(t_start * SR)
            n = int(0.045 * SR)
            prev = 0.0
            for i in range(n):
                j = i0 + i
                if j >= n_total:
                    break
                p = i / n
                env = math.sin(math.pi * p) * math.exp(-p * 3.5)
                w = rng.uniform(-1.0, 1.0)
                hp = w - prev * 0.85
                prev = w
                buf[j] += hp * env * 0.022

    # Gentle fade-in (0.4s) and smooth fade-out (1.2s)
    fi_n = int(0.4 * SR)
    fo_n = int(1.2 * SR)
    for i in range(min(fi_n, n_total)):
        buf[i] *= i / fi_n
    for i in range(min(fo_n, n_total)):
        buf[n_total - 1 - i] *= i / fo_n

    # Subtle 1-pole low-pass warmth pass (~4.5kHz) so backing track stays silky behind voice
    lp = 0.0
    alpha = 0.38
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        raw = bytearray()
        for s in buf:
            lp += alpha * (s - lp)
            raw.extend(struct.pack("<h", int(max(-0.95, min(0.95, lp)) * 32767)))
        wf.writeframes(bytes(raw))


def render_sfx_wav(total_dur: float, events: list[tuple[float, str]], out_wav: Path) -> None:
    n_total = int(math.ceil(total_dur * SR))
    buf = [0.0] * n_total
    rng = random.Random(7)

    for t0, kind in events:
        idx0 = int(t0 * SR)
        if kind == "ding":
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
                buf[j] += sig * 0.44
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
                buf[j] += sig * env * 0.24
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
                buf[j] += lp * env * 0.22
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
                ring = math.sin(2 * math.pi * (900 + 1800 * p) * (i / SR)) * 0.25
                buf[j] += (hp * 0.19 + ring * 0.15) * env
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
                buf[j] += math.sin(ph) * env * 0.19

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        raw = bytearray()
        for s in buf:
            raw.extend(struct.pack("<h", int(max(-0.96, min(0.96, s)) * 32767)))
        wf.writeframes(bytes(raw))


def mix_audio(
    beat_mp3s: list[tuple[Path, float]],
    total_dur: float,
    sfx_events: list[tuple[float, str]],
    work: Path,
    out_m4a: Path,
    add_music: bool = True,
) -> None:
    sfx_wav = work / "sfx.wav"
    render_sfx_wav(total_dur, sfx_events, sfx_wav)

    music_wav = work / "music.wav"
    if add_music:
        render_backing_music_wav(total_dur, music_wav)

    cmd = ["ffmpeg", "-y", "-v", "error"]
    for mp3, _ in beat_mp3s:
        cmd += ["-i", str(mp3)]
    cmd += ["-i", str(sfx_wav)]
    sfx_idx = len(beat_mp3s)
    if add_music:
        cmd += ["-i", str(music_wav)]
        music_idx = sfx_idx + 1

    filters = []
    v_labels = []
    for i, (_, st) in enumerate(beat_mp3s):
        ms = int(round(st * 1000))
        lbl = f"b{i}"
        filters.append(f"[{i}:a]aresample={SR},aformat=channel_layouts=mono,adelay={ms}|{ms},apad=whole_dur={total_dur:.3f}[{lbl}]")
        v_labels.append(f"[{lbl}]")

    # 1. Combine all voice beats into a dedicated voice bus & apply Studio Podcast EQ (warmth + presence + anti-nasal + de-ess)
    filters.append(
        f"{''.join(v_labels)}amix=inputs={len(beat_mp3s)}:duration=first:normalize=0,"
        f"highpass=f=85,"
        f"equalizer=f=150:width_type=o:width=1.2:g=3.2,"
        f"equalizer=f=460:width_type=o:width=1.0:g=-2.2,"
        f"equalizer=f=3400:width_type=o:width=1.4:g=2.6,"
        f"equalizer=f=7600:width_type=o:width=1.2:g=-2.0,"
        f"acompressor=threshold=-19dB:ratio=2.8:attack=6:release=90:makeup=2,"
        f"volume=1.18[voice]"
    )

    # 2. SFX bus
    filters.append(f"[{sfx_idx}:a]aresample={SR},aformat=channel_layouts=mono,volume=0.88,apad=whole_dur={total_dur:.3f}[sfx]")

    # 3. Optional subtle editorial backing music bus (-18 dB relative, side-carved at 2.5kHz so voice stays crystal clear!)
    if add_music:
        filters.append(
            f"[{music_idx}:a]aresample={SR},aformat=channel_layouts=mono,"
            f"equalizer=f=2400:width_type=o:width=1.6:g=-4.5,"
            f"volume=0.30,apad=whole_dur={total_dur:.3f}[bgm]"
        )
        filters.append(
            f"[voice][sfx][bgm]amix=inputs=3:duration=first:normalize=0,"
            f"loudnorm=I=-14:TP=-1.5:LRA=8,aformat=channel_layouts=stereo[aout]"
        )
    else:
        filters.append(
            f"[voice][sfx]amix=inputs=2:duration=first:normalize=0,"
            f"loudnorm=I=-14:TP=-1.5:LRA=8,aformat=channel_layouts=stereo[aout]"
        )

    cmd += [
        "-filter_complex", ";".join(filters),
        "-map", "[aout]",
        "-t", f"{total_dur:.3f}",
        "-ar", "48000",
        "-c:a", "aac",
        "-b:a", "192k",
        str(out_m4a),
    ]
    subprocess.run(cmd, check=True)


async def render(
    config_path: Path,
    out_dir: Path,
    voice_override: str | None = None,
    rate_override: str | None = None,
    pitch: str = "-1Hz",
    out_name: str | None = None,
    add_music: bool = True,
) -> Path:
    spec = json.loads(config_path.read_text(encoding="utf-8"))
    rid = out_name or spec["id"]
    voice = voice_override or spec.get("voice", "fr-CA-ThierryNeural")
    rate = rate_override or spec.get("rate", "+9%")
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"\n⚡ Montage cinétique de {rid} (voix={voice}, rate={rate}, music={add_music})...", flush=True)

    with tempfile.TemporaryDirectory(prefix=f"kin_{rid}_") as tmp:
        work = Path(tmp)
        beats_out = []
        beat_mp3s = []
        sfx_events: list[tuple[float, str]] = []
        cursor = 0.0
        n_beats = len(spec["beats"])

        for idx, b in enumerate(spec["beats"]):
            mp3 = work / f"beat_{idx}.mp3"
            dur, words = await synth_tts(b["narration"], mp3, voice, rate, pitch)
            if idx == 0:
                b_dur = max(2.15, dur + 0.10)
            elif idx == n_beats - 1:
                b_dur = dur + 0.55
            else:
                b_dur = dur + 0.09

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
        print(f"  ⏱️  Durée totale : {total_dur:.2f}s ({total_frames} frames @ {FPS}fps)", flush=True)

        master_m4a = work / "master.m4a"
        mix_audio(beat_mp3s, total_dur, sfx_events, work, master_m4a, add_music=add_music)

        async with async_playwright() as p:
            browser = await p.chromium.launch(
                executable_path="/usr/bin/google-chrome",
                args=["--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage"],
            )
            page = await browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
            await page.goto(f"file://{TEMPLATE}")
            await page.wait_for_load_state("networkidle")
            await page.evaluate("(d) => window.initKineticReel(d)", {"id": rid, "beats": beats_out})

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
                if (fi + 1) % 240 == 0 or fi == total_frames - 1:
                    print(f"  🎞️  Rendu : {int(round((fi + 1) / total_frames * 100))}% ({fi + 1}/{total_frames})", flush=True)
            proc.stdin.close()
            if proc.wait() != 0:
                raise RuntimeError("FFmpeg failed")
            await browser.close()

        mb = out_mp4.stat().st_size / (1024 * 1024)
        print(f"  ✅ Exporté : {out_mp4} ({mb:.2f} Mo)", flush=True)
        return out_mp4


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default=str(ROOT / "reel1_celiapp_kinetic.json"))
    parser.add_argument("--out-dir", default=str(ROOT / "output" / "launch"))
    parser.add_argument("--voice", default=None)
    parser.add_argument("--rate", default=None)
    parser.add_argument("--pitch", default="-1Hz")
    parser.add_argument("--out-name", default=None)
    parser.add_argument("--no-music", action="store_true")
    args = parser.parse_args()
    asyncio.run(
        render(
            Path(args.config),
            Path(args.out_dir),
            voice_override=args.voice,
            rate_override=args.rate,
            pitch=args.pitch,
            out_name=args.out_name,
            add_music=not args.no_music,
        )
    )


if __name__ == "__main__":
    main()
