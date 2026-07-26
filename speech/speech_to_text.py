"""
Speech-to-text using a local Whisper model through HuggingFace transformers.
No external API calls — model runs on-device (CPU or GPU if available).
"""

from __future__ import annotations

import functools
import tempfile
import os

from transformers import pipeline

from config import ASR_MODEL


@functools.lru_cache(maxsize=1)
def _load_asr_pipeline():
    return pipeline("automatic-speech-recognition", model=ASR_MODEL)


def transcribe_audio_bytes(audio_bytes: bytes, suffix: str = ".wav") -> str:
    """Writes audio to a temp file (transformers' ASR pipeline expects a path
    or array) and returns the transcript text.
    """
    asr = _load_asr_pipeline()

    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        tmp.write(audio_bytes)
        tmp_path = tmp.name

    try:
        result = asr(tmp_path)
        return result["text"].strip()
    finally:
        os.remove(tmp_path)
