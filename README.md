# 🎙️ Sage - AI Voice Assistant

> A local AI-powered voice assistant built with Python, Ollama, speech recognition, and Edge TTS.

Sage is an intelligent desktop voice assistant that can understand spoken commands, perform system automation, answer questions using a local large language model, and maintain conversational context—all while running primarily on your own machine.

---

## ✨ Features

### 🎤 Voice Interaction

* Wake word activation ("Sage")
* Speech-to-text using Google Speech Recognition
* Natural text-to-speech with Microsoft Edge TTS
* Automatic sleep mode after inactivity

### 🤖 AI Conversation

* Local LLM powered by Ollama
* Short, natural spoken responses
* Conversation memory
* Context-aware discussions

### 💻 Desktop Automation

* Open websites
* Search Google
* Play YouTube videos
* Close browser tabs
* Close browser windows
* Switch browser tabs
* Pause/Resume media
* Skip forward/backward
* Volume control
* Mute/Unmute

### 🌤 Utility Services

* Weather information
* Extensible service architecture for future APIs

### 🧠 Memory

* Command history
* Conversation history
* Persistent storage

---

# 🏗 Project Structure

```
src/
│
├── ai/
│   └── ollama_client.py
│
├── commands/
│   └── handler.py
│
├── memory/
│   └── memory.py
│
├── services/
│   ├── weather.py
│   └── news.py
│
├── utils/
│   └── logger.py
│
├── config.py
├── main.py
└── .env
```

---

# ⚙️ Technologies Used

* Python
* Ollama
* Edge TTS
* Google Speech Recognition
* SoundDevice
* PyAutoGUI
* yt-dlp
* Requests
* Loguru
* dotenv

---

# 🚀 Installation

## 1. Clone the repository

```bash
git clone https://github.com/

cd sage-assistant
```



## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Install Ollama

Install Ollama and pull your preferred model.

Example:

```bash
ollama pull gemma3:1b
```

---

## 5. Configure Environment Variables

Create a `.env` file.

```
OPENWEATHER_API_KEY=YOUR_KEY
NEWS_API_KEY=YOUR_KEY
```

---

## 6. Run Sage

```bash
python src/main.py
```

---

# 🎤 Example Commands

## Browser

* Open YouTube
* Open GitHub
* Close tab
* Close browser
* Next tab
* Previous tab

---

## Media

* Play Believer
* Pause
* Resume
* Skip
* Back
* Mute
* Volume up
* Volume down
* Increase volume by 10
* Decrease volume by 5

---

## AI

* What is a black hole?
* Explain quantum computing.
* Tell me a joke.
* Summarize machine learning.

---

## Weather

* Weather in Delhi
* Weather in Mumbai
* Weather in London

---

# 🧠 Architecture

```
                User
                  │
                  ▼
          Speech Recognition
                  │
                  ▼
            Wake Word Check
                  │
          ┌───────┴────────┐
          │                │
          ▼                ▼
   Command Handler      Ollama AI
          │                │
          └───────┬────────┘
                  ▼
             Text Response
                  ▼
             Edge TTS Voice
                  ▼
              User Hears
```

---

# 📂 Data Storage

Sage stores:

* Command history
* Conversation history

inside the `data/` directory.

---

# 🔧 Current Features

* Voice-controlled desktop assistant
* Local AI responses
* Browser automation
* Media controls
* YouTube search & playback
* Weather lookup
* Conversation memory
* Wake word activation
* Automatic sleep mode
* Structured logging

---

# 🚧 Planned Features

* Alarms
* Reminders
* Notes
* Calendar
* To-do list
* Email integration
* Spotify integration
* Battery monitoring
* CPU & RAM monitoring
* Screenshots
* Clipboard manager
* Long-term semantic memory
* Plugin system
* SQLite database
* Offline speech recognition (Whisper)
* Voice Activity Detection (VAD)
* Streaming AI responses
* Docker support
* Unit tests

---

# 🤝 Contributing

Contributions, ideas, and bug reports are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Open a pull request.

---

# 📄 License

This project is released under the MIT License.

---

# 👨‍💻 Author

**Kartik Rana**

Built as a personal AI assistant project to explore:

* Artificial Intelligence
* Voice Interfaces
* Desktop Automation
* Local LLMs
* Python Software Engineering

---

## ⭐ If you like this project

Consider giving the repository a ⭐ on GitHub. It helps others discover the project and motivates future development.
