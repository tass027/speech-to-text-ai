🎤 Speech to Text Converter with AI












A AI-powered speech-to-text converter using OpenAI Whisper.
Transcribe audio files into accurate text for lectures, meetings, study notes, podcasts, and more.

🚀 Features

🎧 High-accuracy audio transcription using Whisper AI

📝 Automatic text file output

🔊 Supports multiple audio formats (.mp3, .wav, .m4a)

⚡ CPU & GPU support

🧩 Modular Python code, easy to extend

🔄 Integratable with StudyWithBee Android app

🌐 Optional translation of transcriptions

📁 Project Structure
speech_to_text/
│── test_whisper.py          # Main transcription script
│── requirements.txt         # Python dependencies
│── README.md                # Documentation
│── test.mp3                 # Sample audio
│── src/
│    └── utils.py            # Helper functions
│── examples/
│    ├── sample_output.txt
│    ├── summary_sample.txt
│    └── translation_sample.txt
│── .gitignore

🛠 Requirements

Python 3.8+

pip

FFmpeg (required for audio processing)

Install FFmpeg (Windows):

winget install ffmpeg


Install Python dependencies:

pip install -r requirements.txt

▶️ Usage

Place your audio file in the project folder (or use test.mp3).

Run the transcription:

python test_whisper.py


Optional: specify a custom file:

python test_whisper.py --file my_audio.wav


Transcripts are saved automatically in the output/ folder.

🧠 How It Works

Whisper AI model → speech recognition

Torch → deep learning inference

FFmpeg → audio format processing

Transforms audio → text reliably, even in noisy environments.

🧩 Future Upgrades

🔹 Real-time microphone transcription

🔹 Automatic summaries using LLMs

🔹 Multi-language transcription & translation

🔹 Integration with StudyWithBee app

🔹 Export to PDF or Word

🤝 Contributing

Contributions are welcome!
Open an issue or pull request to collaborate.
Please follow the Contributor Guidelines
 (if available).

🏷 Tags
python, ai, speech-to-text, whisper, openai, machine-learning, deep-learning, audio-processing, transcription, nlp, voice-recognition

📄 License

MIT License. See LICENSE
 for details.