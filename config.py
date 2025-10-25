# Audio Configuration
SAMPLE_RATE = 16000
CHUNK_SIZE = 1024
DEVICE_INDEX = 1  # YOUR MICROPHONE DEVICE INDEX

# Whisper Configuration
WHISPER_MODEL = "base.en"  # Options: tiny.en, base.en, small.en

# Diarization Configuration
MIN_SPEAKERS = 2
MAX_SPEAKERS = 5
SIMILARITY_THRESHOLD = 0.75  # Adjust based on testing

# Real-time Settings
SILENCE_THRESHOLD = 0.5  # seconds
PHRASE_TIME_LIMIT = 30   # seconds
