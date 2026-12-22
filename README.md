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

Speech-to-Text AI is a Python tool that converts audio files into text using the Whisper speech recognition model. It runs from the command line or from an interactive menu, and saves each transcription as a text file. A local AI model (Ollama) can then summarize it, translate it or answer questions about it.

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
- [Ollama](https://ollama.com) with the `llama3.2` model, only for the AI features (`ollama pull llama3.2`)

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

### Transcribe a file

```bash
# Transcribe a file
python test_whisper.py --file lecture.mp3

# Choose the output folder
python test_whisper.py --file meeting.wav --output transcripts/

# Use another Whisper model (tiny, base, small, medium, large)
python test_whisper.py --file audio.mp3 --model medium

# Translate to English
python test_whisper.py --file spanish_audio.mp3 --translate

# Write the time of each segment
python test_whisper.py --file interview.mp3 --timestamps
```

| Option | Description | Default |
|---|---|---|
| `--file` | Audio file to transcribe | Opens the menu |
| `--output` | Folder for the text file | Current folder |
| `--model` | Whisper model | `base` |
| `--language` | Language of the audio (`en`, `fr`, `ar`...) | Detected |
| `--translate` | Translate to English | Off |
| `--timestamps` | Write the time of each segment | Off |

### Interactive menu

```bash
python test_whisper.py
```

The menu records from the microphone, transcribes a file, or shows timestamps. After each transcription, the AI menu can:

- summarize the text
- write meeting notes (topics, decisions, action items)
- translate to another language
- answer questions about the transcription
- extract the key points

### From Python

```python
from test_whisper import transcribe_to_file

path = transcribe_to_file("audio.mp3", output_dir="transcripts", model_size="medium", language="en")
```

## How it works

<div align="center">

<img src="assets/pipeline.svg" alt="Processing pipeline" width="100%">

</div>

1. **Audio loading:** FFmpeg decodes the audio into a compatible format.
2. **Model inference:** the Whisper model processes the audio in chunks.
3. **Speech recognition:** deep learning converts the speech into text.
4. **Output:** the result is saved as a `.txt` file, with timestamps if you ask for them.
5. **AI features (optional):** Ollama summarizes, translates or answers questions about the text, on your own computer.

## Whisper models

<div align="center">

<img src="assets/models.svg" alt="Whisper model comparison" width="100%">

</div>

Bigger models are more accurate but slower. The speeds are approximate relative figures published for Whisper, and the real speed depends on your hardware.

## Project structure

```
speech-to-text-ai/
├── test_whisper.py    # The whole tool: command line, menu, AI features
├── requirements.txt   # Python dependencies
├── assets/            # README graphics
├── LICENSE            # MIT License
└── README.md
```

## Roadmap

**Coming soon**

- [ ] Live transcription while recording
- [ ] Speaker diarization (who said what)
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

**Tasnim Elmehrabi** · [GitHub](https://github.com/tass027) · [LinkedIn](https://www.linkedin.com/in/tasnim-elmehrabi/) · [Issues](https://github.com/tass027/speech-to-text-ai/issues)

## Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) for the speech recognition model
- [FFmpeg](https://ffmpeg.org/) for audio processing
- [Ollama](https://ollama.com) for the local AI features
- [PyTorch](https://pytorch.org/) for the deep learning framework
