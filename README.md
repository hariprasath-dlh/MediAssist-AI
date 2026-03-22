# MediAssist AI – Voice & Chat Healthcare Assistant

Welcome to **MediAssist AI**, a beginner-friendly healthcare chatbot that supports both text and voice interactions! Built purely with Python, this assistant listens to user queries, detects basic intents using keyword matching, and responds with helpful information.

## 🌟 Features

- **Dual Input Modes**: Seamlessly switch between Text input and Voice input.
- **Speech Recognition**: Uses the standard `SpeechRecognition` library to convert voice queries to text.
- **Keyword-based Intent Matching**: Simple and lightweight rule-based system to figure out what the user is asking.
- **Graceful Error Handling**: Manages exceptions and fails gracefully if the microphone is unavailable, timed out, or if speech is unclear.

## 📂 Project Structure

```
MediAssist-AI/
├── main.py            # Main application loop and menu terminal UI
├── intents.py         # Dictionary of intents, keywords, and response logic
├── voice.py           # Speech recognition functions and error handling
├── requirements.txt   # Project dependencies
└── README.md          # Project documentation (this file)
```

## 🛠️ Setup Instructions

### 1. Pre-requisites
Ensure you have Python 3.7+ installed on your system.

### 2. Install Dependencies
Open your terminal or command prompt in the project directory and run the following command to install the required libraries:
```bash
pip install -r requirements.txt
```

> **Note on Windows/Mac**: PyAudio is required to capture microphone audio. It is included in the requirements, but if you encounter errors compiling it, you may need to update your build tools or find a pre-compiled wheel.

### 3. Run the Application
Start the assistant by executing the main file:
```bash
python main.py
```

## 🎯 Supported Intents

You can ask the assistant about:
1. **Eligibility** (e.g., "Am I eligible?", "What is the criteria?")
2. **Appointments** (e.g., "Book an appointment", "Schedule a doctor meet")
3. **Documents** (e.g., "What documents are needed?", "ID proof")
4. **Insurance** (e.g., "Insurance policy", "Claim cover")
5. **Symptoms** (e.g., "I have a fever", "Headache pain")

## 💡 Output Example

```
========================================
Welcome to MediAssist AI
Voice & Chat Healthcare Assistant
========================================
1. Text Input
2. Voice Input
3. Exit
========================================
Select an option (1/2/3): 2

--- Voice Mode ---
Listening... Please speak now.
Processing voice...
Recognized Text: "What documents are needed?"
Bot: You need ID proof, medical records, and insurance documents.
```
