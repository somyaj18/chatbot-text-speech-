# AI Voice & Text Chatbot

Built by [Somya Jain](https://github.com/somyaj18), AI/ML Engineer.

A voice chatbot that listens to speech, generates responses with Groq-hosted Llama 3 (8B), speaks the reply aloud, and connects to a LiveKit room.

## Features

- Speech-to-text: converts user speech into text (SpeechRecognition)
- AI response generation with Groq (llama3-8b-8192)
- Text-to-speech: speaks the AI-generated response aloud (pyttsx3)
- LiveKit room connection using an access token

## Setup

1. Clone the repository and install dependencies:

   ```bash
   git clone https://github.com/somyaj18/chatbot-text-speech-.git
   cd chatbot-text-speech-
   pip install livekit SpeechRecognition pyttsx3 groq
   ```

2. Set your credentials as environment variables — never hard-code them or commit them to the repository. See `.env.example` for the variable names:

   ```bash
   # macOS / Linux
   export LIVEKIT_API_KEY=your_livekit_api_key_here
   export LIVEKIT_API_SECRET=your_livekit_api_secret_here
   export GROQ_API_KEY=your_groq_api_key_here

   # Windows PowerShell
   $env:LIVEKIT_API_KEY="your_livekit_api_key_here"
   $env:LIVEKIT_API_SECRET="your_livekit_api_secret_here"
   $env:GROQ_API_KEY="your_groq_api_key_here"
   ```

3. Run the chatbot:

   ```bash
   python code/main.py
   ```

> ⚠️ Security note: LiveKit and Groq credentials were previously committed to this repository. Those credentials must be treated as compromised — revoke/rotate them in the LiveKit and Groq consoles and use fresh values via the environment variables above. Removing credentials from the latest code does not remove them from git history, so rotation is essential.

## Author

**Somya Jain** — AI/ML Engineer · [GitHub](https://github.com/somyaj18) · [LinkedIn](https://www.linkedin.com/in/somya-jain-142630250/)
