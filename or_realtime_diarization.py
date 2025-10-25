from RealtimeSTT import AudioToTextRecorder
from resemblyzer import VoiceEncoder, preprocess_wav
from supabase import create_client, Client
import numpy as np
import pickle
import os
import pyaudio
import wave
import tempfile
import queue
from datetime import datetime

# Import Supabase credentials
try:
    from supabase_config import SUPABASE_URL, SUPABASE_KEY
except ImportError:
    print("❌ Error: supabase_config.py not found!")
    print("Create it with your Supabase URL and KEY")
    exit(1)

class ORDiarizer:
    def __init__(self, profiles_path="speaker_profiles.pkl"):
        print("Initializing OR Diarization System...")
        
        # Initialize Supabase client
        try:
            self.supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
            print("✅ Connected to Supabase")
        except Exception as e:
            print(f"❌ Failed to connect to Supabase: {e}")
            exit(1)
        
        # Load speaker profiles
        if not os.path.exists(profiles_path):
            print(f"❌ Speaker profiles not found at {profiles_path}")
            print("Please run enroll_speakers.py first!")
            exit(1)
        
        with open(profiles_path, "rb") as f:
            self.speaker_profiles = pickle.load(f)
        
        print(f"✅ Loaded {len(self.speaker_profiles)} speaker profiles")
        print(f"Speakers: {list(self.speaker_profiles.keys())}")
        
        # Initialize voice encoder
        print("Loading voice encoder...")
        self.encoder = VoiceEncoder()
        
        # Audio recording parameters
        self.RATE = 16000
        self.CHUNK = 1024
        self.is_recording = False
        self.current_audio = []
        
        # Initialize speech-to-text recorder
        print("Initializing speech recognition...")
        self.recorder = AudioToTextRecorder(
            model="base.en",
            language="en",
            spinner=False,
            use_microphone=True
        )
        print("✅ System ready!")
    
    def save_to_database(self, speaker_id, confidence, text):
        """Save conversation to Supabase"""
        try:
            data = {
                "speaker_id": speaker_id,
                "confidence": float(confidence),
                "text": text
            }
            
            result = self.supabase.table("conversations").insert(data).execute()
            print(f"💾 Saved to database: ID={result.data[0]['id']}")
            return True
            
        except Exception as e:
            print(f"❌ Database error: {e}")
            return False
    
    def identify_speaker(self, audio_file):
        """Identify speaker from audio file"""
        try:
            wav = preprocess_wav(audio_file)
            if len(wav) < self.RATE * 0.5:
                return "Unknown", 0.0
            
            embedding = self.encoder.embed_utterance(wav)
            
            max_similarity = 0
            identified_speaker = "Unknown"
            
            for speaker_name, profile_embedding in self.speaker_profiles.items():
                similarity = np.dot(embedding, profile_embedding)
                if similarity > max_similarity:
                    max_similarity = similarity
                    identified_speaker = speaker_name
            
            return identified_speaker, max_similarity
        except Exception as e:
            print(f"Error identifying speaker: {e}")
            return "Unknown", 0.0
    
    def audio_callback(self, in_data, frame_count, time_info, status):
        """Callback for audio recording"""
        if self.is_recording:
            self.current_audio.append(in_data)
        return (in_data, pyaudio.paContinue)
    
    def start_audio_capture(self):
        """Start capturing audio in background"""
        self.p = pyaudio.PyAudio()
        self.stream = self.p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=self.RATE,
            input=True,
            frames_per_buffer=self.CHUNK,
            stream_callback=self.audio_callback
        )
        self.stream.start_stream()
    
    def stop_audio_capture(self):
        """Stop audio capture"""
        if hasattr(self, 'stream'):
            self.stream.stop_stream()
            self.stream.close()
        if hasattr(self, 'p'):
            self.p.terminate()
    
    def save_audio_segment(self):
        """Save current audio segment to temp file"""
        if not self.current_audio:
            return None
        
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.wav')
        wf = wave.open(temp_file.name, 'wb')
        wf.setnchannels(1)
        wf.setsampwidth(self.p.get_sample_size(pyaudio.paInt16))
        wf.setframerate(self.RATE)
        wf.writeframes(b''.join(self.current_audio))
        wf.close()
        
        self.current_audio = []
        return temp_file.name
    
    def process_text(self, text, speaker, confidence):
        """Process recognized text with speaker info and save to database"""
        print(f"\n{'='*60}")
        print(f"[{speaker}] (confidence: {confidence:.2f})")
        print(f">>> {text}")
        print(f"{'='*60}")
        
        # Save to Supabase
        self.save_to_database(speaker, confidence, text)
    
    def start(self):
        """Start real-time diarization"""
        print("\n" + "="*60)
        print("OR REAL-TIME DIARIZATION SYSTEM ACTIVE")
        print("="*60)
        print("\nListening... Speak now!")
        print("Press Ctrl+C to stop\n")
        
        # Start background audio capture
        self.start_audio_capture()
        
        try:
            while True:
                # Start recording audio
                self.is_recording = True
                
                # Get transcribed text
                text = self.recorder.text()
                
                # Stop recording
                self.is_recording = False
                
                if text and text.strip():
                    print(f"\n[Transcribed]: {text}")
                    
                    # Save and identify speaker
                    audio_file = self.save_audio_segment()
                    
                    if audio_file:
                        try:
                            speaker, confidence = self.identify_speaker(audio_file)
                            self.process_text(text, speaker, confidence)
                        finally:
                            try:
                                os.unlink(audio_file)
                            except:
                                pass
                    else:
                        print(f"[Unknown Speaker]: {text}")
                        self.save_to_database("Unknown", 0.0, text)
                    
        except KeyboardInterrupt:
            print("\n\n✅ System stopped by user")
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()
        finally:
            self.stop_audio_capture()

if __name__ == "__main__":
    print("="*60)
    print("OR REAL-TIME DIARIZATION SYSTEM WITH SUPABASE")
    print("="*60)
    
    try:
        diarizer = ORDiarizer()
        diarizer.start()
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
