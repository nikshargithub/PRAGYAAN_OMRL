import pickle
import numpy as np
from resemblyzer import VoiceEncoder, preprocess_wav
import os

print("="*60)
print("SPEAKER PROFILE VERIFICATION")
print("="*60)

# Load profiles
if not os.path.exists('speaker_profiles.pkl'):
    print("❌ speaker_profiles.pkl not found!")
    exit(1)

with open('speaker_profiles.pkl', 'rb') as f:
    profiles = pickle.load(f)

print(f"\n✅ Loaded {len(profiles)} speaker profiles:")
for name, embedding in profiles.items():
    print(f"  - {name}: embedding shape {embedding.shape}")

# Check if audio files still exist
print("\n📁 Checking original audio files:")
audio_files = ['surgeon.wav', 'nurse.wav', 'anesthesiologist.wav']
for audio_file in audio_files:
    if os.path.exists(audio_file):
        print(f"  ✅ {audio_file} exists")
        
        # Re-test the embedding
        encoder = VoiceEncoder()
        wav = preprocess_wav(audio_file)
        embed = encoder.embed_utterance(wav)
        
        # Compare with all profiles
        print(f"\n  Similarity scores for {audio_file}:")
        for name, profile_embed in profiles.items():
            similarity = np.dot(embed, profile_embed)
            print(f"    {name}: {similarity:.4f}")
    else:
        print(f"  ❌ {audio_file} not found")

print("\n" + "="*60)
print("CROSS-COMPARISON TEST")
print("="*60)
print("Testing how similar different speakers are:")

speaker_names = list(profiles.keys())
for i, name1 in enumerate(speaker_names):
    for name2 in speaker_names[i+1:]:
        similarity = np.dot(profiles[name1], profiles[name2])
        print(f"{name1} vs {name2}: {similarity:.4f}")
        if similarity > 0.8:
            print(f"  ⚠️ WARNING: Very similar! May cause confusion")
        else:
            print(f"  ✅ Good separation")

print("\n💡 Tips:")
print("- Similarity should be HIGH (>0.9) when comparing same speaker")
print("- Similarity should be LOW (<0.8) when comparing different speakers")
print("- If cross-speaker similarity is too high, re-record with more distinct voices")
