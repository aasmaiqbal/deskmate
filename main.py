from speech import record_audio
from brain import transcribe

print("""
🌸 Lily v1.0
desktop assistant
Starting.....""")

audio_file = record_audio()
text = transcribe(audio_file)
print("\n i heard you say: ")
print(text)