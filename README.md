# AI Support Chatbot

A minimal Generative AI chatbot in Python using the OpenAI Responses API.

## Features
- Multi-turn conversation history
- System instruction
- Environment-variable API key
- Simple terminal interface
- Clean separation between UI and model call

## Setup
```bash
pip install -r requirements.txt
```

Set `OPENAI_API_KEY` in your environment, then run:
```bash
python chatbot.py
```

The model name can be changed with `OPENAI_MODEL`.
