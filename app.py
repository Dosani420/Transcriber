from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import uuid
from pathlib import Path
from typing import Dict

from flask import Flask, jsonify, render_template, request
from yt_dlp import YoutubeDL

from script import transcribe_file

app = Flask(__name__)

BASE_DIR = Path(__file__).parent
WORK_DIR = BASE_DIR / "workspace"
WORK_DIR.mkdir(exist_ok=True)

DEFAULT_FFMPEG_PATH = (
    os.getenv("FFMPEG_PATH")
    or ("C:\\ffmpeg\\bin\\ffmpeg.exe" if os.name == "nt" else "ffmpeg")
)


class TranscriptionError(RuntimeError):
    pass


def download_youtube_audio(url: str, target_dir: Path) -> Path:
    """
    Download the best available audio stream using yt-dlp.
    """

    target_dir.mkdir(parents=True, exist_ok=True)
    ydl_opts: Dict = {
        "format": "bestaudio/best",
        "outtmpl": str(target_dir / "%(id)s.%(ext)s"),
        "quiet": True,
        "no_warnings": True,
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        downloaded_path = Path(ydl.prepare_filename(info))

    if not downloaded_path.exists():
        raise TranscriptionError("Failed to download audio with yt-dlp.")

    return downloaded_path


def convert_to_wav(source_path: Path, target_dir: Path) -> Path:
    """
    Convert downloaded media to a mono 16kHz WAV via ffmpeg.
    """

    target_dir.mkdir(parents=True, exist_ok=True)
    wav_path = target_dir / f"{source_path.stem}.wav"

    cmd = [
        DEFAULT_FFMPEG_PATH,
        "-y",
        "-i",
        str(source_path),
        "-ac",
        "1",
        "-ar",
        "16000",
        str(wav_path),
    ]
    try:
        subprocess.run(cmd, check=True, capture_output=True)
    except FileNotFoundError as exc:
        raise TranscriptionError(
            "ffmpeg not found. Update the FFMPEG_PATH env var to your ffmpeg.exe."
        ) from exc
    except subprocess.CalledProcessError as exc:
        raise TranscriptionError(f"ffmpeg failed: {exc.stderr.decode()}") from exc

    return wav_path


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/transcribe")
def transcribe():
    payload = request.get_json(silent=True) or {}
    video_url = payload.get("url")
    prompt = payload.get("prompt")

    if not video_url:
        return jsonify({"error": "You must provide a YouTube URL."}), 400

    session_dir = Path(tempfile.mkdtemp(prefix="transcriber_", dir=WORK_DIR))
    try:
        downloaded_path = download_youtube_audio(video_url, session_dir)
        wav_path = convert_to_wav(downloaded_path, session_dir)
        transcript = transcribe_file(wav_path, prompt=prompt)
    except Exception as exc:  # noqa: BLE001
        return jsonify({"error": str(exc)}), 500
    finally:
        shutil.rmtree(session_dir, ignore_errors=True)

    text_output = transcript.get("text") or transcript.get("segments")
    return jsonify(
        {
            "text": transcript.get("text"),
            "raw": transcript,
            "segments": transcript.get("segments", []),
            "meta": {
                "video_url": video_url,
            },
        }
    )


if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "1") == "1"
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=debug_mode)

