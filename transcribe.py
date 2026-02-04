#!/usr/bin/env python3
"""Transcribe audio using faster-whisper with timing."""
import sys
import time
from faster_whisper import WhisperModel

if len(sys.argv) < 2:
    print("Usage: python transcribe.py <audio_file>")
    sys.exit(1)

audio_path = sys.argv[1]

print("Loading model 'small'...")
start = time.time()
model = WhisperModel("small", device="cpu", compute_type="int8")
load_time = time.time() - start
print(f"Model loaded in {load_time:.2f}s\n")

print(f"Transcribing: {audio_path}")
start = time.time()
segments, info = model.transcribe(audio_path, beam_size=5)
transcribe_time = time.time() - start

print(f"Detected language: {info.language} (probability: {info.language_probability:.2f})")
print(f"Transcription time: {transcribe_time:.2f}s\n")
print("=" * 50)
print("TRANSCRIPTION:")
print("=" * 50)

full_text = []
for segment in segments:
    text = segment.text.strip()
    full_text.append(text)
    print(f"[{segment.start:.2f}s -> {segment.end:.2f}s] {text}")

print("\n" + "=" * 50)
print(f"FULL TEXT:\n{' '.join(full_text)}")
print("=" * 50)
print(f"\nTotal time: {load_time + transcribe_time:.2f}s (load: {load_time:.2f}s, transcribe: {transcribe_time:.2f}s)")
