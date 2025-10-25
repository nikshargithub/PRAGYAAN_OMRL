import pickle
import os

if os.path.exists('speaker_profiles.pkl'):
    with open('speaker_profiles.pkl', 'rb') as f:
        profiles = pickle.load(f)
    
    print(f"✅ Speaker profiles loaded successfully!")
    print(f"Number of enrolled speakers: {len(profiles)}")
    print(f"Speaker names: {list(profiles.keys())}")
    
    for name, embedding in profiles.items():
        print(f"\n{name}:")
        print(f"  Embedding shape: {embedding.shape}")
        print(f"  Embedding type: {type(embedding)}")
else:
    print("❌ speaker_profiles.pkl not found!")
