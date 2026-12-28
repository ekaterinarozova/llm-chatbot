# LLM Chatbot
 
Small Python experiments with language models and speech recognition, built as course exercises.
 
## Files
 
| File | What it does |
|---|---|
| `chatbot.py` | Terminal chatbot using BlenderBot |
| `chatbot_llm.py` | Terminal chatbot using SmolLM2 |
| `simple_speech2text.py` | Transcribes `downloaded_audio.mp3` with Whisper |
| `speech2text_app.py` | Web app for transcribing audio |
| `speech_analyzer.py` | Transcribes audio and lists the key points |
| `worker.py` | Question answering over a PDF |
| `server.py` | Flask API for `worker.py` |
 
## Setup
 
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
 
Transcribing audio also needs `ffmpeg` installed. The first run downloads the models.
 
`speech_analyzer.py`, `worker.py` and `server.py` use IBM watsonx.ai with the course lab's project. Outside the lab, you need your own watsonx credentials and project ID.
 
## Usage
 
```bash
python3 chatbot_llm.py
```
 
To ask questions about a PDF, start the API with `python3 server.py`, then in a second terminal:
 
```bash
curl -F "file=@document.pdf" http://127.0.0.1:8000/process-document
curl -H "Content-Type: application/json" -d '{"userMessage": "What is this document about?"}' http://127.0.0.1:8000/process-message
```
 
