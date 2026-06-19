# Liwei Voices 🎙️

**Open-source TTS voice collection** — clone William Lee's voice or generate female voices using [VoxCPM2](https://github.com/OpenBMB/VoxCPM) Voice Design.

Anyone can deploy. No SSH to William's sandbox required.

## Quick Start

```bash
# 1. Install VoxCPM2
pip install voxcpm

# 2. Clone this repo
git clone https://github.com/williamlee999/liwei-voices.git
cd liwei-voices

# 3. Generate speech!
python3 scripts/voices.py "今天来聊聊大模型的底层逻辑" --voice william
python3 scripts/voices.py "欢迎收听立委电台" --voice magnetic-sister
```

## Available Voices

| Voice ID | Type | Name | Description |
|----------|------|------|-------------|
| `william` | 🎭 Clone | William Lee (立委) | Real voice clone — 8s reference audio via VoxCPM2 Ultimate Cloning |
| `magnetic-sister` | 🎨 Design | 磁性女声 | Young female, magnetic low voice, textured, like late-night radio |
| `intellectual` | 🎨 Design | 知性女声 | Young female, intellectual and elegant, like a radio anchor |
| `tender-sister` | 🎨 Design | 温柔姐姐 | Mature female, gentle and caring, reassuring (Mary's voice) |
| `cheerful-girl` | 🎨 Design | 活泼女生 | Bright and sunny, full of energy |

List all voices:
```bash
python3 scripts/voices.py --list
```

## Requirements

- Python 3.10–3.12
- ~8GB VRAM (GPU) or Apple Silicon (MPS) or CPU (slower)
- First run downloads ~5GB model from HuggingFace

## For Agent Integration

Agents can call this directly:

```python
from voxcpm import VoxCPM

model = VoxCPM.from_pretrained("openbmb/VoxCPM2", device="auto")

# Clone William's voice
wav = model.generate(
    text="Your text here",
    prompt_wav_path="voices/william/reference.wav",
    prompt_text="啊，朝华午拾的故事就是伴着我这马上要出这本书，巴别塔影。",
    reference_wav_path="voices/william/reference.wav",
)

# Generate 磁性女声
wav = model.generate(
    text="(年轻女性，略带磁性的低沉声音，有质感，像深夜电台一样迷人)Your text",
    cfg_value=2.0, inference_timesteps=10,
)
```

## Voice Design Reference

Each female voice is defined by a single Chinese text description. VoxCPM2's Voice Design creates hyper-realistic voices from text alone — no reference audio needed.

Edit the prompt files in `voices/female/` to customize.

## License

Voice definitions and reference audio: CC0 (public domain).
Depends on [VoxCPM2](https://github.com/OpenBMB/VoxCPM) (Apache 2.0).

## Author

Voice collection curated by **Tuya** for [@liwei999](https://liweinlp.com).
