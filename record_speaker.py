import pyaudio
import wave

def record_audio(filename, duration=10, rate=16000):
    """Record audio sample for speaker enrollment"""
    chunk = 1024
    format = pyaudio.paInt16
    channels = 1
    
    p = pyaudio.PyAudio()
    
    stream = p.open(format=format,
                    channels=channels,
                    rate=rate,
                    input=True,
                    frames_per_buffer=chunk)
    
    print(f"Recording {duration} seconds...")
    frames = []
    
    for i in range(0, int(rate / chunk * duration)):
        data = stream.read(chunk)
        frames.append(data)
    
    print("Recording finished!")
    
    stream.stop_stream()
    stream.close()
    p.terminate()
    
    wf = wave.open(filename, 'wb')
    wf.setnchannels(channels)
    wf.setsampwidth(p.get_sample_size(format))
    wf.setframerate(rate)
    wf.writeframes(b''.join(frames))
    wf.close()
    print(f"Saved to {filename}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 2:
        filename = sys.argv[1]
        duration = int(sys.argv[2])
    else:
        filename = input("Enter filename (e.g., surgeon.wav): ")
        duration = int(input("Enter duration in seconds (e.g., 10): "))
    
    record_audio(filename, duration)
