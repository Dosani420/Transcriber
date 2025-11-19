<div align="center">

# 🎬 Groq Video Transcriber

**A modern web application for transcribing YouTube videos using Groq's Whisper API**

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Groq](https://img.shields.io/badge/Groq-Whisper-orange.svg)](https://groq.com/)

*Transform any YouTube video into accurate, timestamped transcripts with a sleek web interface*

</div>

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [Screenshots](#-screenshots)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

- 🎥 **YouTube Video Support** - Simply paste a YouTube URL and get instant transcription
- 🎯 **High Accuracy** - Powered by Groq's `whisper-large-v3-turbo` model for precise transcriptions
- ⏱️ **Timestamped Segments** - View transcripts with detailed time-stamped segments
- 💬 **Optional Prompts** - Provide context prompts to improve transcription accuracy
- 🎨 **Modern UI** - Sleek Bootstrap 5 interface with responsive design
- 📋 **Copy to Clipboard** - Easy copy functionality for quick text extraction
- 🔄 **Auto Cleanup** - Automatic temporary file cleanup after transcription
- ⚡ **Fast Processing** - Efficient audio extraction and conversion pipeline

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Backend** | Flask 3.0+ |
| **AI Model** | Groq Whisper Large V3 Turbo |
| **Video Download** | yt-dlp |
| **Audio Processing** | FFmpeg |
| **Frontend** | Bootstrap 5, Vanilla JavaScript |
| **Language** | Python 3.10+ |

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.10+** - [Download Python](https://www.python.org/downloads/)
- **FFmpeg** - [Download FFmpeg](https://ffmpeg.org/download.html)
  - Windows: Extract to `C:\ffmpeg\bin\` or add to PATH
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt-get install ffmpeg`
<!--- **Groq API Key** - [Get your API key](https://console.groq.com/)-->

---

## 🚀 Installation

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd Transciber_main
```

### Step 2: Create Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuration

### Environment Variables

Set up your environment variables before running the application:

**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY = "your-groq-api-key-here"
$env:FFMPEG_PATH = "C:\ffmpeg\bin\ffmpeg.exe"  # Only if ffmpeg isn't on PATH
$env:FLASK_DEBUG = "1"  # Optional: Enable debug mode
$env:PORT = "5000"      # Optional: Change port (default: 5000)
```

**macOS/Linux:**
```bash
export GROQ_API_KEY="your-groq-api-key-here"
export FFMPEG_PATH="/usr/bin/ffmpeg"  # Only if ffmpeg isn't on PATH
export FLASK_DEBUG=1
export PORT=5000
```

### Permanent Environment Variables (Recommended)

Create a `.env` file in the project root (make sure it's in `.gitignore`):

```env
GROQ_API_KEY=your-groq-api-key-here
FFMPEG_PATH=C:\ffmpeg\bin\ffmpeg.exe  # Windows
# FFMPEG_PATH=/usr/bin/ffmpeg          # macOS/Linux
FLASK_DEBUG=1
PORT=5000
```

---

## 💻 Usage

### Running the Application

**Option 1: Using Flask CLI**
```bash
flask --app app run
```

**Option 2: Using Python**
```bash
python app.py
```

The application will start on `http://127.0.0.1:5000`

### Using the Web Interface

1. **Open your browser** and navigate to `http://127.0.0.1:5000`
2. **Paste a YouTube URL** in the input field
3. **(Optional)** Add a context prompt to improve transcription accuracy
   - Example: "This is a technical podcast about machine learning"
4. **Click "Transcribe"** and wait for processing
5. **View results:**
   - Full transcript text
   - Timestamped segments
   - Copy to clipboard functionality

### Example YouTube URLs

- Full video: `https://www.youtube.com/watch?v=dQw4w9WgXcQ`
- Shorts: `https://www.youtube.com/shorts/VIDEO_ID`
- With timestamp: `https://www.youtube.com/watch?v=VIDEO_ID&t=120s`

---

## 📁 Project Structure

```
Transciber_main/
│
├── app.py                 # Main Flask application with routes
├── script.py              # Groq transcription API helper
├── requirements.txt       # Python dependencies
│
├── templates/
│   └── index.html        # Bootstrap 5 web interface
│
├── static/
│   ├── css/
│   │   └── style.css     # Custom styling
│   └── js/
│       └── main.js       # Frontend JavaScript logic
│
├── workspace/            # Temporary files directory (auto-created)
└── README.md            # This file
```

---

## 🔧 How It Works

```
YouTube URL
    ↓
[yt-dlp] Download best audio stream
    ↓
[FFmpeg] Convert to 16 kHz mono WAV
    ↓
[Groq API] Transcribe with Whisper Large V3 Turbo
    ↓
Display transcript with timestamps
    ↓
Clean up temporary files
```

### Process Flow

1. **Video Download**: Uses `yt-dlp` to fetch the best available audio stream
2. **Audio Conversion**: Converts downloaded audio to 16 kHz mono WAV format (optimal for Whisper)
3. **Transcription**: Sends audio file to Groq's API with optional context prompt
4. **Response Processing**: Parses the JSON response to extract text and segments
5. **Display**: Renders transcript in the web interface with copy functionality
6. **Cleanup**: Automatically removes temporary files after processing

---

## 📸 Screenshots

> *Add screenshots of your application here*

**Screenshot Placeholders:**
- Homepage with input form
- Transcription results with timestamps
- Segment breakdown view

---

## 🔍 Troubleshooting

### Common Issues

**❌ FFmpeg not found**
```
Error: ffmpeg not found
```
**Solution**: Ensure FFmpeg is installed and set `FFMPEG_PATH` environment variable

**❌ Groq API Error**
```
Error: Invalid API key
```
**Solution**: Verify your `GROQ_API_KEY` is correctly set and valid

**❌ YouTube Download Failed**
```
Error: Failed to download audio with yt-dlp
```
**Solution**: 
- Check your internet connection
- Verify the YouTube URL is valid and accessible
- Update yt-dlp: `pip install --upgrade yt-dlp`

**❌ Port Already in Use**
```
Error: Address already in use
```
**Solution**: Change the port using `$env:PORT = "5001"` or kill the process using port 5000

### Disk Space

⚠️ **Note**: Large videos require significant disk space during processing. Ensure adequate free space in your workspace directory.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- [Groq](https://groq.com/) for providing the Whisper API
- [OpenAI Whisper](https://github.com/openai/whisper) for the transcription model
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) for YouTube video downloading
- [FFmpeg](https://ffmpeg.org/) for audio processing
- [Flask](https://flask.palletsprojects.com/) for the web framework
- [Bootstrap](https://getbootstrap.com/) for the UI framework

---

<div align="center">

**Made with ❤️ for easy video transcription**

⭐ Star this repo if you find it helpful!

</div>
