import sounddevice as sd
from scipy.io.wavfile import write
import os

SAMPLE_RATE = 16000
DURATION = 5  

def record_audio(filename="audio/input.wav"):
  os.makedirs("audio", exist_ok=True)

  print("\nListening...")

  recording = sd.rec(
    int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='int16')
  
  sd.wait() 

  write(filename, SAMPLE_RATE, recording)

  print("Recording saved")

  return filename