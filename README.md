# 🎤 AI Speech-to-Text Converter

<div align="center">

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenAI Whisper](https://img.shields.io/badge/Powered%20by-OpenAI%20Whisper-412991.svg)](https://github.com/openai/whisper)

**Transcribe audio to text with state-of-the-art AI accuracy**

Transform lectures, meetings, podcasts, and interviews into searchable, editable text using OpenAI's Whisper model.

[Features](#-features) • [Quick Start](#-quick-start) • [Usage](#️-usage) • [Documentation](#-documentation) • [Contributing](#-contributing)

</div>

---

## ✨ Features

- **🎯 High-Accuracy Transcription** - Powered by OpenAI Whisper for industry-leading speech recognition
- **🌍 Multi-Language Support** - Transcribe and translate audio in 99+ languages
- **📁 Flexible Format Support** - Works with MP3, WAV, M4A, FLAC, OGG, and more
- **⚡ Hardware Acceleration** - Automatic GPU detection with CPU fallback
- **📝 Smart Output** - Auto-generated text files with timestamps and metadata
- **🔧 Extensible Architecture** - Modular codebase for easy customization
- **🔗 Integration Ready** - API-friendly design for app integration (StudyWithBee compatible)
- **🎚️ Noise Handling** - Robust performance even in challenging audio conditions

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- FFmpeg (audio processing)
- 4GB RAM minimum (8GB recommended for large files)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/tass027/speech-to-text-ai.git
cd speech-to-text-ai
```

2. **Install FFmpeg**
```bash
# Windows
winget install ffmpeg

# macOS
brew install ffmpeg

# Linux (Ubuntu/Debian)
sudo apt update && sudo apt install ffmpeg
```

3. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

4. **Verify installation**
```bash
python test_whisper.py --help
```

## 🖥️ Usage

### Basic Transcription

```bash
# Use default test audio
python test_whisper.py

# Transcribe specific file
python test_whisper.py --file lecture.mp3

# Specify output directory
python test_whisper.py --file meeting.wav --output transcripts/
```

### Advanced Options

```bash
# Use specific Whisper model (tiny, base, small, medium, large)
python test_whisper.py --file audio.mp3 --model medium

# Translate to English
python test_whisper.py --file spanish_audio.mp3 --translate

# Enable timestamps
python test_whisper.py --file interview.mp3 --timestamps
```

### Python API

```python
from src.utils import transcribe_audio

# Simple transcription
result = transcribe_audio("audio.mp3")
print(result["text"])

# With options
result = transcribe_audio(
    audio_path="audio.mp3",
    model="medium",
    language="en",
    translate=False
)
```

## 📁 Project Structure

```
speech-to-text-ai/
├── 📄 test_whisper.py          # Main CLI script
├── 📄 requirements.txt         # Dependencies
├── 📄 README.md                # This file
├── 📄 LICENSE                  # MIT License
├── 🔧 .gitignore              # Git ignore rules
├── 🎵 test.mp3                # Sample audio file
├── 📂 src/
│   ├── __init__.py
│   ├── utils.py               # Core transcription functions
│   ├── preprocessing.py       # Audio preprocessing
│   └── postprocessing.py      # Text formatting & cleanup
├── 📂 output/                 # Generated transcriptions
├── 📂 examples/
│   ├── sample_output.txt      # Example transcription
│   ├── summary_sample.txt     # AI-generated summary
│   └── translation_sample.txt # Translation example
└── 📂 tests/
    └── test_transcription.py  # Unit tests
```

## 🧠 How It Works

```mermaid
graph LR
    A[Audio Input] --> B[FFmpeg Processing]
    B --> C[Whisper Model]
    C --> D[Transcription]
    D --> E[Post-Processing]
    E --> F[Text Output]
```

1. **Audio Loading** - FFmpeg decodes audio into compatible format
2. **Model Inference** - Whisper AI processes audio chunks
3. **Speech Recognition** - Deep learning converts speech to text
4. **Post-Processing** - Formatting, punctuation, and cleanup
5. **Output Generation** - Saves as .txt with metadata

## 📊 Model Comparison

| Model  | Size  | Speed | Accuracy | Best For |
|--------|-------|-------|----------|----------|
| tiny   | 39M   | ⚡⚡⚡⚡ | ⭐⭐⭐   | Quick tests |
| base   | 74M   | ⚡⚡⚡⚡ | ⭐⭐⭐⭐  | Real-time |
| small  | 244M  | ⚡⚡⚡   | ⭐⭐⭐⭐  | Balanced |
| medium | 769M  | ⚡⚡     | ⭐⭐⭐⭐⭐ | Production |
| large  | 1550M | ⚡      | ⭐⭐⭐⭐⭐ | Maximum accuracy |

## 🔮 Roadmap

### Coming Soon
- [ ] 🎙️ Real-time microphone transcription
- [ ] 📊 Speaker diarization (who said what)
- [ ] 🤖 AI-powered summarization
- [ ] 📱 StudyWithBee app integration
- [ ] 📄 Export to PDF, Word, SRT
- [ ] 🌐 Web interface (Flask/FastAPI)
- [ ] 🔍 Keyword extraction and tagging

### Future Considerations
- [ ] Batch processing for multiple files
- [ ] Cloud API deployment
- [ ] Custom model fine-tuning
- [ ] Video subtitle generation

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

Please read our [Contributing Guidelines](CONTRIBUTING.md) and [Code of Conduct](CODE_OF_CONDUCT.md).

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) for the speech recognition model
- [FFmpeg](https://ffmpeg.org/) for audio processing
- [PyTorch](https://pytorch.org/) for deep learning framework
- StudyWithBee team for inspiration and collaboration

## 📧 Contact & Support

- **Issues**: [GitHub Issues](https://github.com/tass027/speech-to-text-ai/issues)
- **Discussions**: [GitHub Discussions](https://github.com/tass027/speech-to-text-ai/discussions)
- **Email**: tasnimmehrabi992@gmail.com

---

<div align="center">

**⭐ If you find this project useful, please consider giving it a star!**

Made with ❤️ by [Tasnim Elmehrabi](https://github.com/tass027)

</div>
