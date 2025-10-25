import os
from resemblyzer import VoiceEncoder, preprocess_wav
import numpy as np
import pickle

encoder = VoiceEncoder()
speaker_profiles = {}

def enroll_speaker(audio_file, speaker_name):
    """Enroll a speaker from an audio file"""
    if not os.path.exists(audio_file):
        print(f"❌ Warning: {audio_file} not found, skipping...")
        return False
    
    print(f"Enrolling {speaker_name} from {audio_file}...")
    try:
        wav = preprocess_wav(audio_file)
        embed = encoder.embed_utterance(wav)
        speaker_profiles[speaker_name] = embed
        print(f"✅ Enrolled {speaker_name}")
        return True
    except Exception as e:
        print(f"❌ Error enrolling {speaker_name}: {e}")
        return False

# Enroll your recorded speakers
print("\n=== Enrolling Speakers ===\n")
enroll_speaker("surgeon.wav", "Surgeon")
enroll_speaker("nurse.wav", "Nurse")
enroll_speaker("anesthesiologist.wav", "Anesthesiologist")  # Optional

# Save profiles
if speaker_profiles:
    with open("speaker_profiles.pkl", "wb") as f:
        pickle.dump(speaker_profiles, f)
    print(f"\n✅ SUCCESS! {len(speaker_profiles)} speaker profile(s) saved to 'speaker_profiles.pkl'")
    print(f"Enrolled speakers: {list(speaker_profiles.keys())}")
else:
    print("\n❌ No speakers enrolled! Check your audio files.")
