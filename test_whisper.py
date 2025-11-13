import whisper
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import tempfile
import os
from collections import Counter
import re
import ollama
from datetime import datetime

# Emplacement de ffmpeg si nécessaire
os.environ["FFMPEG_BINARY"] = r"C:\Users\TASNIM\Desktop\ffmpeg-8.0-essentials_build\bin\ffmpeg.exe"
os.environ["FFPROBE_BINARY"] = r"C:\Users\TASNIM\Desktop\ffmpeg-8.0-essentials_build\bin\ffprobe.exe"

class WhisperSTT:
    def __init__(self, model_size="base"):
        print(f"Loading Whisper {model_size} model...")
        self.model = whisper.load_model(model_size)
        print("Model loaded successfully!\n")
        print("Device used:", self.model.device)
        self.last_transcription = ""
    
    def transcribe_file(self, audio_file_path):
        try:
            print(f"\nTranscribing file: {audio_file_path}")
            result = self.model.transcribe(audio_file_path)
            text = result["text"]
            self.last_transcription = text
            print("Transcription completed!\n")
            print("Transcription:\n", text)
            
            # Save transcription
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"transcription_{timestamp}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(text)
            print(f"Saved to {filename}")
            
            # AI Features Menu
            self.ai_features_menu(text)
            
            return text
        except Exception as e:
            print("Error:", e)
            return None

    def record_and_transcribe(self, duration=5, sample_rate=16000):
        try:
            print(f"\nRecording audio for {duration} seconds...")
            audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype=np.int16)
            sd.wait()
            print("Recording complete!")

            audio_float32 = audio.astype(np.float32) / 32768.0

            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp_file:
                temp_path = temp_file.name
                wav.write(temp_path, sample_rate, audio_float32)

            print("Transcribing...")
            result = self.model.transcribe(temp_path)
            text = result["text"]
            self.last_transcription = text
            print("Transcription completed!\n")
            print("Transcription:\n", text)

            # AI Features Menu
            self.ai_features_menu(text)

            return text
        except Exception as e:
            print("Error:", e)
            return None
        finally:
            if 'temp_path' in locals() and os.path.exists(temp_path):
                os.unlink(temp_path)

    def transcribe_with_timestamps(self, audio_file_path):
        try:
            print(f"\nTranscribing with timestamps: {audio_file_path}")
            result = self.model.transcribe(audio_file_path, word_timestamps=True)
            text = result["text"]
            self.last_transcription = text
            print("Transcription completed!\n")
            print("Full Text:\n", text)
            print("\nTimestamps:")
            for segment in result["segments"]:
                start = segment["start"]
                end = segment["end"]
                seg_text = segment["text"]
                print(f"[{start:.2f}s - {end:.2f}s]: {seg_text}")

            # AI Features Menu
            self.ai_features_menu(text)

            return result
        except Exception as e:
            print("Error:", e)
            return None

    def ai_features_menu(self, text):
        """Menu for AI-powered features using Ollama"""
        while True:
            print("\n=== AI Features (Powered by Ollama) ===")
            print("1. Summarize")
            print("2. Generate meeting notes (action items, decisions)")
            print("3. Translate to another language")
            print("4. Ask questions about the transcription")
            print("5. Extract key points")
            print("6. Back to main menu")
            
            choice = input("Choose an option: ").strip()
            
            if choice == "1":
                self.ai_summarize(text)
            elif choice == "2":
                self.ai_meeting_notes(text)
            elif choice == "3":
                self.ai_translate(text)
            elif choice == "4":
                self.ai_qa(text)
            elif choice == "5":
                self.ai_key_points(text)
            elif choice == "6":
                break
            else:
                print("Invalid choice. Try again.")

    def ai_summarize(self, text):
        """AI-powered summarization using Ollama"""
        try:
            print("\n🤖 Generating AI summary...")
            
            prompt = f"""Please provide a concise summary of the following transcription:

{text}

Summary:"""
            
            response = ollama.chat(
                model='llama3.2',
                messages=[{'role': 'user', 'content': prompt}]
            )
            
            summary = response['message']['content']
            print("\n📝 Summary:\n", summary)
            
            # Save summary
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"summary_{timestamp}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(summary)
            print(f"\nSaved to {filename}")
            
        except Exception as e:
            print(f"Error: {e}")
            print("Make sure Ollama is running and llama3.2 model is installed.")
            print("Run: ollama pull llama3.2")

    def ai_meeting_notes(self, text):
        """Generate structured meeting notes with action items"""
        try:
            print("\n🤖 Generating meeting notes...")
            
            prompt = f"""Analyze this meeting transcription and create structured notes with:

1. Main Topics Discussed
2. Key Decisions Made
3. Action Items (who needs to do what)
4. Important Dates/Deadlines mentioned
5. Participants (if mentioned)

Transcription:
{text}

Please format the notes clearly with headers and bullet points."""
            
            response = ollama.chat(
                model='llama3.2',
                messages=[{'role': 'user', 'content': prompt}]
            )
            
            notes = response['message']['content']
            print("\n📊 Meeting Notes:\n", notes)
            
            # Save meeting notes
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"meeting_notes_{timestamp}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("MEETING NOTES\n")
                f.write("=" * 50 + "\n\n")
                f.write(notes)
            print(f"\nSaved to {filename}")
            
        except Exception as e:
            print(f"Error: {e}")
            print("Make sure Ollama is running and llama3.2 model is installed.")

    def ai_translate(self, text):
        """Translate transcription to another language"""
        try:
            print("\nAvailable languages: French (fr), Spanish (es), Arabic (ar), German (de), Italian (it), etc.")
            target_lang = input("Enter target language (e.g., 'French', 'Arabic'): ").strip()
            
            if not target_lang:
                print("No language specified.")
                return
            
            print(f"\n🤖 Translating to {target_lang}...")
            
            prompt = f"""Translate the following text to {target_lang}. Only provide the translation, nothing else:

{text}"""
            
            response = ollama.chat(
                model='llama3.2',
                messages=[{'role': 'user', 'content': prompt}]
            )
            
            translation = response['message']['content']
            print(f"\n🌍 Translation ({target_lang}):\n", translation)
            
            # Save translation
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"translation_{target_lang}_{timestamp}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"Translation to {target_lang}:\n\n")
                f.write(translation)
            print(f"\nSaved to {filename}")
            
        except Exception as e:
            print(f"Error: {e}")
            print("Make sure Ollama is running and llama3.2 model is installed.")

    def ai_qa(self, text):
        """Ask questions about the transcription"""
        try:
            print("\n💬 Ask questions about the transcription (type 'back' to return)")
            
            while True:
                question = input("\nYour question: ").strip()
                
                if question.lower() in ['back', 'exit', 'quit']:
                    break
                
                if not question:
                    continue
                
                print("\n🤖 Thinking...")
                
                prompt = f"""Based on this transcription, answer the following question:

Transcription:
{text}

Question: {question}

Answer:"""
                
                response = ollama.chat(
                    model='llama3.2',
                    messages=[{'role': 'user', 'content': prompt}]
                )
                
                answer = response['message']['content']
                print(f"\n💡 Answer:\n{answer}")
                
        except Exception as e:
            print(f"Error: {e}")
            print("Make sure Ollama is running and llama3.2 model is installed.")

    def ai_key_points(self, text):
        """Extract key points from transcription"""
        try:
            print("\n🤖 Extracting key points...")
            
            prompt = f"""Extract the most important key points from this transcription as a bullet list:

{text}

Key Points:"""
            
            response = ollama.chat(
                model='llama3.2',
                messages=[{'role': 'user', 'content': prompt}]
            )
            
            key_points = response['message']['content']
            print("\n🔑 Key Points:\n", key_points)
            
            # Save key points
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"key_points_{timestamp}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(key_points)
            print(f"\nSaved to {filename}")
            
        except Exception as e:
            print(f"Error: {e}")
            print("Make sure Ollama is running and llama3.2 model is installed.")

def main():
    print("=" * 60)
    print("  WHISPER + OLLAMA AI - Speech-to-Text with AI Features")
    print("=" * 60)
    
    stt = WhisperSTT(model_size="base")
    
    while True:
        print("\n=== Main Menu ===")
        print("1. Record and transcribe")
        print("2. Transcribe audio file")
        print("3. Transcribe with timestamps")
        print("4. Ask questions about last transcription")
        print("5. Quit")
        
        choice = input("Choose an option: ").strip()
        
        if choice == "1":
            try:
                duration = int(input("Recording duration (seconds): ").strip())
                stt.record_and_transcribe(duration=duration)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "2":
            file_path = input("Enter audio file path: ").strip()
            stt.transcribe_file(file_path)
        elif choice == "3":
            file_path = input("Enter audio file path: ").strip()
            stt.transcribe_with_timestamps(file_path)
        elif choice == "4":
            if stt.last_transcription:
                stt.ai_qa(stt.last_transcription)
            else:
                print("No transcription available. Please transcribe an audio file first.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
if __name__ == "__main__":
    main()