# Dictionary of keywords and their corresponding responses
# Keys are intents, values contain a list of keywords and a response string.

INTENTS = {
    "eligibility": {
        "keywords": ["eligible", "eligibility", "qualify", "criteria", "who can"],
        "response": "To check your eligibility, please provide your age, location, and income details."
    },
    "appointment": {
        "keywords": ["appointment", "book", "schedule", "meet", "doctor"],
        "response": "You can book an appointment through our website or by calling our toll-free number at 1-800-MED-HELP."
    },
    "documents": {
        "keywords": ["document", "documents", "id", "proof", "records", "need"],
        "response": "You need ID proof, medical records, and insurance documents."
    },
    "insurance": {
        "keywords": ["insurance", "cover", "claim", "policy"],
        "response": "We accept major insurance providers. Please share your policy number to verify coverage."
    },
    "symptoms": {
        "keywords": ["symptom", "symptoms", "pain", "fever", "cough", "sick", "headache"],
        "response": "Please consult a registered medical practitioner for a proper diagnosis based on your symptoms. If it's an emergency, call 911."
    }
}

def get_intent_response(user_input):
    """
    Checks the user input against keywords to determine the intent.
    Returns the appropriate response.
    """
    user_input = user_input.lower()
    
    for intent, data in INTENTS.items():
        for keyword in data["keywords"]:
            if keyword in user_input:
                return data["response"]
                
    return "I'm sorry, I didn't understand that. Could you please rephrase? You can ask about eligibility, appointments, documents, insurance, or symptoms."
