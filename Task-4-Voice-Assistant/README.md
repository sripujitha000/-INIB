# Task 4 – Python Voice Assistant

## Project Description
The Python Voice Assistant is a voice-controlled application that uses speech recognition and text-to-speech technology to interact with users. It can understand voice commands and perform tasks such as checking weather updates, searching the web, setting reminders, and answering basic questions.

## Features
- Voice input using a microphone.
- Speech recognition to understand user commands.
- Text-to-speech responses.
- Weather information.
- Google web search.
- Reminder scheduling.
- Basic conversational responses.
- Time and date information.
- WolframAlpha integration for answering computational questions.
- Error handling for improved reliability.

## Technologies Used
- Python
- SpeechRecognition
- PyAudio
- pyttsx3
- Requests
- WolframAlpha API

## Project Structure

```text
Task-4-Voice-Assistant/
│
├── voice_assistant.py
├── test_assistant.py
└── README.md
```

## Installation

### 1. Install Python
Install Python 3.13 or a compatible version.

### 2. Install Required Libraries

```bash
python -m pip install PyAudio SpeechRecognition pyttsx3 requests wolframalpha
```

### 3. Configure WolframAlpha API

Create an App ID through the WolframAlpha Developer Portal.

Set the environment variable in PowerShell:

```powershell
$env:WOLFRAMALPHA_APP_ID="YOUR_APP_ID"
```

Keep your API key private. Do not upload it to GitHub.

## How to Run

Open the terminal in the project folder and execute:

```bash
python voice_assistant.py
```

Speak clearly into your microphone to give commands.

## Example Voice Commands

- Hello
- What time is it?
- What is today's date?
- Weather in Hyderabad
- Search for Python tutorials
- Remind me in 2 minutes to study
- Stop

## Run Unit Tests

Execute:

```bash
python -m unittest -v test_assistant.py
```

## Testing
The application includes unit tests to verify basic conversational responses, time and date commands, weather and search command handling, and exit functionality.

## Learning Outcomes
- Understanding Python programming.
- Working with speech recognition.
- Implementing text-to-speech functionality.
- Integrating external APIs.
- Handling exceptions and user commands.
- Writing unit tests.

## Internship
**Organization:** Intern Infobyte  
**Domain:** Python Programming  
**Task:** Task 4 – Voice Assistant

## Author
Sri Pujitha Teki
