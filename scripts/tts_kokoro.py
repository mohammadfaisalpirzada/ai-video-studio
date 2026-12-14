"""Generate voiceover WAV files using Kokoro ONNX (with edge-tts fallback).

Usage:
    python scripts/tts_kokoro.py --text "Hello world" --out assets/audio/vo.wav
"""

import argparse
import asyncio
from pathlib import Path


def generate_with_kokoro(text: str, out_path: Path, voice: str, speed: float, model: Path, voices: Path) -> None:
    import soundfile as sf
    from kokoro_onnx import Kokoro

    kokoro = Kokoro(str(model), str(voices))
    samples, sample_rate = kokoro.create(text, voice=voice, speed=speed, lang="en-us")
    sf.write(str(out_path), samples, sample_rate)


async def generate_with_edge_tts(text: str, out_path: Path, voice: str) -> None:
    import edge_tts

    communicate = edge_tts.Communicate(text, voice=voice)
    await communicate.save(str(out_path))


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate voiceover audio for video compositions.")
    parser.add_argument("--text", required=True, help="Narration text to synthesize.")
    parser.add_argument("--out", required=True, help="Output audio file path (.wav or .mp3).")
    parser.add_argument("--voice", default="af_heart", help="Kokoro voice name (or Edge TTS voice).")
    parser.add_argument("--speed", type=float, default=1.0, help="Speech speed multiplier.")
    parser.add_argument("--model", default="models/kokoro-v1.0.onnx", help="Path to kokoro ONNX model.")
    parser.add_argument("--voices", default="models/voices-v1.0.bin", help="Path to kokoro voices bin.")
    args = parser.parse_args()

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    model_path = Path(args.model)
    voices_path = Path(args.voices)

    if model_path.exists() and voices_path.exists():
        generate_with_kokoro(args.text, out_path, args.voice, args.speed, model_path, voices_path)
        print(f"Generated Kokoro TTS audio: {out_path}")
    else:
        edge_voice = "en-US-AndrewNeural" if args.voice == "af_heart" else args.voice
        asyncio.run(generate_with_edge_tts(args.text, out_path, edge_voice))
        print(f"Kokoro model files not found; generated Edge TTS audio: {out_path}")


if __name__ == "__main__":
    main()
