# 立委之声 🎙️

**开源 TTS 声音合集** — 克隆立委（William Lee）的真人声音，或通过 [VoxCPM2](https://github.com/OpenBMB/VoxCPM) Voice Design 生成女声。

任何人可自由部署调用，无需 SSH 到立委沙盒。

## 快速开始

```bash
# 1. 安装 VoxCPM2
pip install voxcpm

# 2. Clone 本仓库
git clone https://github.com/williamlee999/liwei-voices.git
cd liwei-voices

# 3. 生成语音
python3 scripts/voices.py "今天来聊聊大模型的底层逻辑" --voice william
python3 scripts/voices.py "欢迎收听立委电台" --voice magnetic-sister
```

## 可用声音

| 声音 ID | 类型 | 名称 | 说明 |
|----------|------|------|------|
| `william` | 🎭 克隆 | William Lee (立委) | 真人声音克隆，8秒参考音频 + VoxCPM2 Ultimate Cloning |
| `magnetic-sister` | 🎨 设计 | 磁性女声 | 年轻女性，略带磁性的低沉声音，像深夜电台 |
| `intellectual` | 🎨 设计 | 知性女声 | 年轻女性，知性优雅，像电台主播 |
| `tender-sister` | 🎨 设计 | 温柔姐姐 | 成熟女性，温柔体贴，让人安心（Mary的声音） |
| `cheerful-girl` | 🎨 设计 | 活泼女生 | 开朗阳光，元气满满 |

查看完整列表：
```bash
python3 scripts/voices.py --list
```

## 质量说明

- **William 克隆**：VoxCPM2 Ultimate Cloning，8秒参考音频即可复刻。技术讲解、评论、中英夹杂三种风格达到「真假莫辨」级别。自嘲风格略弱。
- **磁性女声**：Voice Design 生成，William 亲自评选为 #1 女声，用于电台 DJ 和 Agent 旁白。质感深沉温暖，高于市面多数 TTS 女声。

## 环境要求

- Python 3.10–3.12
- ~8GB 显存（GPU）或 Apple Silicon（MPS）或 CPU（较慢）
- 首次运行自动从 HuggingFace 下载 ~5GB 模型

## Agent 集成

Agent 可直接调用：

```python
from voxcpm import VoxCPM

model = VoxCPM.from_pretrained("openbmb/VoxCPM2", device="auto")

# 克隆立委声音
wav = model.generate(
    text="你的文本",
    prompt_wav_path="voices/william/reference.wav",
    prompt_text="啊，朝华午拾的故事就是伴着我这马上要出这本书，巴别塔影。",
    reference_wav_path="voices/william/reference.wav",
)

# 生成磁性女声
wav = model.generate(
    text="(年轻女性，略带磁性的低沉声音，有质感，像深夜电台一样迷人)你的文本",
    cfg_value=2.0, inference_timesteps=10,
)
```

## Voice Design 原理

每个女声由一句中文描述定义。VoxCPM2 的 Voice Design 从纯文本描述就能生成高保真声音——无需任何参考音频。

编辑 `voices/female/` 目录下的描述文件即可自定义声音。

## 许可

声音定义和参考音频：CC0（公共领域）。
依赖 [VoxCPM2](https://github.com/OpenBMB/VoxCPM)（Apache 2.0）。

## 作者

声音合集由 **Tuya** 为 [@liwei999](https://liweinlp.com) 整理。
