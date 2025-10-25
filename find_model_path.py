from TTS.utils.manage import ModelManager
import os

mm = ModelManager()
base_path = mm.output_prefix
model_path = os.path.join(base_path, 'tts_models--multilingual--multi-dataset--xtts_v2')

if os.path.exists(model_path):
    print(f'Found model at: {model_path}')
else:
    print(f'Model not found. Downloading...')
    from TTS.api import TTS
    tts = TTS(model_name='tts_models/multilingual/multi-dataset/xtts_v2', gpu=False)
    print(f'Model downloaded to: {model_path}')

print(f'\nTo set environment variable, run this command:')
print(f'C:\Users\YourUsername\AppData\Local\tts\tts_models--multilingual--multi-dataset--xtts_v2 = \"{model_path}\"')
