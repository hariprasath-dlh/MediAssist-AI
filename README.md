# 🏥 MediAssist AI – Voice & Chat Healthcare Assistant

MediAssist AI is a healthcare assistant chatbot that simulates a voice agent using text-based interaction and optional speech recognition. It processes user queries using NLP-based intent matching and provides automated responses for healthcare-related questions such as eligibility, appointments, documents, and symptoms.

---

## 📌 Features

* 💬 Text-based healthcare chatbot
* 🎤 Optional voice input using speech recognition
* 🧠 Intent detection using keyword-based NLP
* ⚡ Fast and real-time responses
* 🔁 Continuous chat loop until exit
* 📂 Beginner-friendly and lightweight implementation

---

## 🛠️ Tech Stack

* Python
* SpeechRecognition (for voice input)
* Natural Language Processing (NLP)

---

## 📁 Project Structure
```
MediAssist-AI/
│── main.py
│── intents.py
│── voice.py
│── requirements.txt
│── README.md
```
---

## ⚙️ How It Works

1. User selects input mode (Text or Voice)
2. For voice input, speech is converted into text using ASR
3. The system analyzes the input text
4. Intent is detected using keyword matching
5. A predefined response is generated
6. The chatbot continues until the user exits

---

## ▶️ How to Run the Project

### Step 1: Clone the repository

git clone https://github.com/YOUR_USERNAME/MediAssist-AI.git

### Step 2: Navigate to the project folder

cd MediAssist-AI

### Step 3: Install dependencies

pip install -r requirements.txt

### Step 4: Run the application

python main.py

---

## 🧪 Sample Interaction

Select an option (1/2/3): 1

You: What documents are required?
Bot: You need ID proof, medical records, and insurance details.

---

## 🧠 Key Concept

This project uses **intent-based NLP**, where user queries are analyzed and matched with predefined categories such as eligibility, appointment, documents, insurance, and symptoms. Based on the detected intent, the system generates an appropriate response.

---

## 🎯 Future Improvements

* Web-based chatbot interface
* Integration with real healthcare APIs
* Advanced NLP using spaCy or transformers
* Multi-language support
* Improved voice recognition accuracy

---

## 👨‍💻 Author

Hariprasath
B.Tech Artificial Intelligence and Data Science

---

## 📌 Note

This project is developed for academic purposes to simulate a healthcare voice agent using NLP techniques and optional speech recognition.
