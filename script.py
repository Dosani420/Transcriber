"""
Utility helpers for sending audio files to Groq's Whisper transcription API.

This module exposes a single helper, `transcribe_file`, which accepts the path
to a locally stored audio file (WAV/MP3/etc.), submits it to Groq, and returns
the parsed transcription response as a Python dictionary.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict, Optional

from groq import Groq


def _build_client() -> Groq:
    api_key = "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"
    
    return Groq(api_key=api_key)


def transcribe_file(
    audio_path: str | Path,
    *,
    prompt: Optional[str] = None,
    temperature: float = 0.0,
) -> Dict[str, Any]:
    """
    Submit `audio_path` to Groq and return the verbose JSON transcription payload.
    """

    client = _build_client()
    audio_path = Path(audio_path)
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    with audio_path.open("rb") as audio_file:
        response = client.audio.transcriptions.create(
            model="whisper-large-v3-turbo",
            file=(audio_path.name, audio_file.read()),
            prompt=prompt,
            response_format="verbose_json",
            timestamp_granularities=["segment"],
            language="en",
            temperature=temperature,
        )

    # The Groq client returns a pydantic object; convert it to a dict for JSON use.
    return response.to_dict() if hasattr(response, "to_dict") else dict(response)


if __name__ == "__main__":
    import json
    import sys

    if len(sys.argv) < 2:
        raise SystemExit("Usage: python script.py /path/to/audio.wav")

    result = transcribe_file(sys.argv[1])
    print(json.dumps(result, indent=2))