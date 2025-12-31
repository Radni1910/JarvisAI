# 🤖 OpenAI + Python Powered AI Desktop Assistant (Windows)

A **Python-based AI Desktop Assistant for Windows** that listens to voice commands, opens websites, and answers questions using **OpenAI**, while speaking responses in a **human-like voice** using Windows SAPI.

---

## ✨ Features

- 🎤 Voice recognition using SpeechRecognition
- 🔊 Natural text-to-speech using Windows SAPI (pywin32)
- 🤖 Intelligent responses powered by OpenAI
- 🌐 Voice-controlled website opening
  - YouTube
  - Google
  - Wikipedia
- 🔁 Continuous listening loop
- 🛑 Graceful handling of OpenAI API quota limits
- 🔐 Secure API key handling using a separate `config.py` file

---

## 🛠️ Technologies Used

- Python
- SpeechRecognition
- PyAudio
- pywin32 (Windows SAPI)
- OpenAI API

---

## 💻 Platform

- **Windows only**
  - Uses Windows SAPI for text-to-speech

---

##  Installation

- **Install required dependencies:**

pip install SpeechRecognition pywin32 pyaudio openai

---

## ▶️ How to Run
python main.py

---