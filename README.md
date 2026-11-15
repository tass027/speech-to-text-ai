<div align="center">

<img src="assets/banner.svg" alt="Speech-to-Text AI" width="100%">

<br>

![Python](https://img.shields.io/badge/Python-3.8%2B-7c3aed?style=flat-square&logo=python&logoColor=white)
![Whisper](https://img.shields.io/badge/OpenAI-Whisper-a855f7?style=flat-square)
![FFmpeg](https://img.shields.io/badge/FFmpeg-Audio-d946ef?style=flat-square&logo=ffmpeg&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-ec4899?style=flat-square)

**Transcribe lectures, meetings, podcasts and interviews into searchable, editable text with OpenAI Whisper.**

[Overview](#overview) · [Features](#features) · [Quick start](#quick-start) · [Usage](#usage) · [How it works](#how-it-works) · [Models](#whisper-models) · [Roadmap](#roadmap) · [Author](#author)

</div>

---

## Overview

Speech-to-Text AI is a Python tool that converts audio files into text using the Whisper speech recognition model. It runs from the command line or from Python code, and saves each transcription as a text file.

**Problem.** Lectures, meetings and interviews are long recordings that are hard to search, review or quote.

**Solution.** An automatic transcription pipeline that turns any audio file into text you can search, edit and reuse, in the original language or translated to English.

<div align="center">

<img src="assets/metrics.svg" alt="Project at a glance" width="100%">

</div>

## Features

<div align="center">

<img src="assets/features.svg" alt="Main features" width="100%">

</div>

## Quick start

**Prerequisites**

- Python 3.8 or higher
- FFmpeg (audio processing)
- 4 GB of RAM minimum (8 GB recommended for large files)

```bash
# 1. Clone the repository
git clone https://github.com/tass027/speech-to-text-ai.git
cd speech-to-text-ai

# 2. Install FFmpeg
winget install ffmpeg                        # Windows
brew install ffmpeg                          # macOS
sudo apt update && sudo apt install ffmpeg   # Linux (Ubuntu/Debian)

# 3. Install the Python dependencies
pip install -r requirements.txt

# 4. Check the installation
python test_whisper.py --help
```

## Usage

### Basic transcription

```bash
# Use the default test audio
python test_whisper.py

# Transcribe a specific file
python test_whisper.py --file lecture.mp3

# Choose the output directory
python test_whisper.py --file meeting.wav --output transcripts/
```

### Advanced options

```bash
# Use a specific Whisper model (tiny, base, small, medium, large)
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

## How it works

<div align="center">

<img src="assets/pipeline.svg" alt="Processing pipeline" width="100%">

</div>

1. **Audio loading:** FFmpeg decodes the audio into a compatible format.
2. **Model inference:** the Whisper model processes the audio in chunks.
3. **Speech recognition:** deep learning converts the speech into text.
4. **Post-processing:** formatting, punctuation and cleanup.
5. **Output:** the result is saved as a `.txt` file with metadata.

## Whisper models

<div align="center">

<img src="assets/models.svg" alt="Whisper model comparison" width="100%">

</div>

Bigger models are more accurate but slower. The speeds are approximate relative figures published for Whisper, and the real speed depends on your hardware.

## Project structure

```
speech-to-text-ai/
├── test_whisper.py            # Main CLI script
├── requirements.txt           # Dependencies
├── test.mp3                   # Sample audio file
├── src/
│   ├── __init__.py
│   ├── utils.py               # Core transcription functions
│   ├── preprocessing.py       # Audio preprocessing
│   └── postprocessing.py      # Text formatting and cleanup
├── output/                    # Generated transcriptions
├── examples/
│   ├── sample_output.txt      # Example transcription
│   ├── summary_sample.txt     # AI-generated summary
│   └── translation_sample.txt # Translation example
├── tests/
│   └── test_transcription.py  # Unit tests
├── assets/                    # README graphics
├── LICENSE                    # MIT License
└── README.md
```

## Roadmap

**Coming soon**

- [ ] Real-time microphone transcription
- [ ] Speaker diarization (who said what)
- [ ] AI-powered summarization
- [ ] Integration with the [Study with Bee](https://github.com/tass027/study-with-bee) app
- [ ] Export to PDF, Word and SRT
- [ ] Web interface (Flask or FastAPI)
- [ ] Keyword extraction and tagging

**Future considerations**

- [ ] Batch processing for multiple files
- [ ] Cloud API deployment
- [ ] Custom model fine-tuning
- [ ] Video subtitle generation

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a Pull Request.

## License

Distributed under the MIT License. See the [LICENSE](LICENSE) file.

## Author

**Tasnim Elmehrabi** · [GitHub](https://github.com/tass027) · [LinkedIn](https://www.linkedin.com/in/VOTRE-PROFIL) · [Issues](https://github.com/tass027/speech-to-text-ai/issues)

## Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) for the speech recognition model
- [FFmpeg](https://ffmpeg.org/) for audio processing
- [PyTorch](https://pytorch.org/) for the deep learning framework
