#!/usr/bin/env python3
"""
キケロ『アルキアス弁護論』第16節 3バージョン聴き比べ音声合成スクリプト
  1) 古典ラテン語原文 (Before)
  2) L3 破滅ロマンス語 Compact/Euphony (After: ユーラシア異世界弁論)
  3) L4 終末声調崩壊版 Tonogenesis (After: 4声調版)

Note:
  - L3/L4 の TTS 読み上げプロンプトは `cataclysm/engine.py` の Compact/Euphony 出力
    (`Quod sī nōn hīs tantus fructus ostenderētur...`) を英語/国際音声TTS向けに
    可読転写したものであり、生成時に既定では `.mp3` のみを保存し一時 `.wav` は自動削除する
    （`--keep-wav` 指定時のみ無圧縮 `.wav` も保持）。
"""

import argparse
import subprocess
import sys
import wave
from pathlib import Path
from google import genai
from google.genai import types

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

OUT_DIR = Path(__file__).resolve().parent / "audio"
OUT_DIR.mkdir(parents=True, exist_ok=True)
MODEL = "gemini-2.5-flash-preview-tts"

TASKS = [
    (
        "cicero_01_latin_original",
        "Charon",
        "Say solemnly and resonantly like a Classical Roman orator: "
        "Quod si non his tantus fructus ostenderetur, et si ex his studiis delectatio sola peteretur, "
        "tamen, ut opinor, hanc animi adversionem humanissimam ac liberalissimam iudicaretis.",
    ),
    (
        "cicero_02_l3_cataclysmic",
        "Charon",
        "Say solemnly and fluently like an ancient Eurasian courtroom orator, with dramatic pauses at commas: "
        "Fwöd hai nun aish sonsh khish ishtad-rwar, yat hai yash aish ishtozhsh tarashöth hwar fat-rwar, "
        "seing, it awair, onk emy advar-syon imanyashm ok liwararyashm yasharwash.",
    ),
    (
        "cicero_03_l4_tonal",
        "Orus",
        "Say clearly and rhythmically like a classical Vietnamese or Cantonese tonal orator with distinct rising and falling tones on each syllable: "
        "Fwö hai nun ai son khi ishtad-rwar, ya hai ya ai ishtozh tarashö hwar fat-rwar, "
        "seing, i awair, on emy advar-syon imanyashm o liwararyashm yasharwa.",
    ),
]


def save_pcm_to_wav(pcm_bytes: bytes, path: Path, sample_rate: int = 24000) -> None:
    if pcm_bytes[:4] == b"RIFF":
        path.write_bytes(pcm_bytes)
        return
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(pcm_bytes)


def main() -> None:
    parser = argparse.ArgumentParser(description="Synthesize Cicero Pro Archia §16 audio showcase (Gemini TTS)")
    parser.add_argument(
        "--keep-wav",
        action="store_true",
        help="Keep intermediate uncompressed .wav files alongside .mp3 outputs (default: remove temporary .wav)",
    )
    args = parser.parse_args()

    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for stem, voice, prompt in TASKS:
        print(f"Synthesizing {stem} (voice={voice})...")
        pcm = None
        for attempt in range(1, 4):
            resp = client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_modalities=["AUDIO"],
                    speech_config=types.SpeechConfig(
                        voice_config=types.VoiceConfig(
                            prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice)
                        )
                    ),
                ),
            )
            cand = resp.candidates[0] if resp.candidates else None
            if cand and cand.content and cand.content.parts:
                for part in cand.content.parts:
                    if getattr(part, "inline_data", None) and part.inline_data.data:
                        pcm = part.inline_data.data
                        break
            if pcm:
                break
            print(f"  attempt {attempt} empty (finish_reason={cand.finish_reason if cand else None}), retrying...")
        if not pcm:
            raise RuntimeError(f"Failed to synthesize {stem}")

        wav_path = OUT_DIR / f"{stem}.wav"
        mp3_path = OUT_DIR / f"{stem}.mp3"
        save_pcm_to_wav(pcm, wav_path)
        dur = (wav_path.stat().st_size - 44) / (24000 * 2)
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav_path), "-b:a", "192k", str(mp3_path)],
            check=True,
        )
        if not args.keep_wav:
            wav_path.unlink(missing_ok=True)
            print(f"  OK -> {mp3_path.name} ({dur:.1f}s; temporary WAV removed)")
        else:
            print(f"  OK -> {wav_path.name} ({dur:.1f}s) & {mp3_path.name}")


if __name__ == "__main__":
    main()
