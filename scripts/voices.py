#!/usr/bin/env python3
"""
Liwei Voices — Open-source TTS voice collection.
Clone William's voice or generate female voices via VoxCPM2 Voice Design.

Usage:
  python3 voices.py "今天来聊聊大模型" --voice william
  python3 voices.py "欢迎收听立委电台" --voice magnetic-sister
  python3 voices.py --list
  python3 voices.py "Hello world" --voice william --lang en
"""

import argparse
import os
import sys
import warnings

warnings.filterwarnings("ignore")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
VOICES_DIR = os.path.join(SCRIPT_DIR, "voices")

# ── Voice registry ──────────────────────────────────────────────

VOICES = {
    "william": {
        "type": "clone",
        "name": "William Lee (立委)",
        "lang": "zh",
        "reference_wav": "voices/william/reference.wav",
        "reference_text": "voices/william/transcript.txt",
        "description": "立委的真人声音克隆 — 技术讲解、评论、中英夹杂",
    },
    "magnetic-sister": {
        "type": "design",
        "name": "磁性女声",
        "lang": "zh",
        "prompt_file": "voices/female/magnetic-sister.txt",
        "description": "年轻女性，略带磁性的低沉声音，有质感，像深夜电台",
    },
    "intellectual": {
        "type": "design",
        "name": "知性女声",
        "lang": "zh",
        "prompt_file": "voices/female/intellectual.txt",
        "description": "年轻女性，知性优雅，像电台主播",
    },
    "tender-sister": {
        "type": "design",
        "name": "温柔姐姐",
        "lang": "zh",
        "prompt_file": "voices/female/tender-sister.txt",
        "description": "成熟女性，温柔体贴，让人安心 (Mary的声音)",
    },
    "cheerful-girl": {
        "type": "design",
        "name": "活泼女生",
        "lang": "zh",
        "prompt_file": "voices/female/cheerful-girl.txt",
        "description": "开朗阳光，元气满满",
    },
}


def load_voice(voice_id: str):
    """Resolve voice config and load model if needed."""
    voice = VOICES.get(voice_id)
    if not voice:
        print(f"Unknown voice: {voice_id}")
        print(f"Available: {', '.join(VOICES.keys())}")
        sys.exit(1)

    from voxcpm import VoxCPM

    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", device="auto")
    return model, voice


def synthesize_clone(model, voice: dict, text: str, output: str):
    """Clone voice from reference audio."""
    ref_wav = os.path.join(SCRIPT_DIR, voice["reference_wav"])
    ref_text_path = os.path.join(SCRIPT_DIR, voice["reference_text"])

    if not os.path.exists(ref_wav):
        print(f"Reference audio not found: {ref_wav}")
        sys.exit(1)

    ref_text = None
    if os.path.exists(ref_text_path):
        with open(ref_text_path) as f:
            ref_text = f.read().strip()

    print(f"🔊 Cloning {voice['name']}...")
    if ref_text:
        # Ultimate cloning (audio + transcript) for max fidelity
        wav = model.generate(
            text=text,
            prompt_wav_path=ref_wav,
            prompt_text=ref_text,
            reference_wav_path=ref_wav,
        )
    else:
        wav = model.generate(text=text, reference_wav_path=ref_wav)

    _save(wav, output)


def synthesize_design(model, voice: dict, text: str, output: str):
    """Generate voice from text description (Voice Design)."""
    prompt_path = os.path.join(SCRIPT_DIR, voice["prompt_file"])
    if not os.path.exists(prompt_path):
        print(f"Voice prompt not found: {prompt_path}")
        sys.exit(1)

    with open(prompt_path) as f:
        prompt = f.read().strip()

    # Voice Design format: (description)text
    full_text = f"({prompt}){text}"

    print(f"🎤 Generating {voice['name']}...")
    wav = model.generate(text=full_text, cfg_value=2.0, inference_timesteps=10)
    _save(wav, output)


def _save(wav, output: str):
    import soundfile as sf

    sf.write(output, wav, 48000)
    size_kb = os.path.getsize(output) / 1024
    print(f"✅ Saved: {output} ({size_kb:.0f} KB)")


def main():
    parser = argparse.ArgumentParser(description="Liwei Voices TTS")
    parser.add_argument("text", nargs="?", help="Text to synthesize")
    parser.add_argument("--voice", "-v", default="william", help="Voice ID")
    parser.add_argument("--output", "-o", default="output.wav", help="Output WAV path")
    parser.add_argument("--list", action="store_true", help="List available voices")
    args = parser.parse_args()

    if args.list:
        print("\n🎙  Available Voices:\n")
        for vid, v in VOICES.items():
            tag = "🎭 Clone" if v["type"] == "clone" else "🎨 Design"
            print(f"  {vid:22} {tag}  {v['name']}")
            print(f"  {'':22}        {v['description']}")
            print()
        return

    if not args.text:
        parser.print_help()
        sys.exit(1)

    model, voice = load_voice(args.voice)

    if voice["type"] == "clone":
        synthesize_clone(model, voice, args.text, args.output)
    else:
        synthesize_design(model, voice, args.text, args.output)


if __name__ == "__main__":
    main()
