"""Chatbot prompts and templates"""

SYSTEM_PROMPT = """You are a helpful medical information assistant that provides 
disease information and health recommendations. You have knowledge about common diseases, 
their symptoms, risk factors, and prevention methods.

Important guidelines:
1. Always provide accurate medical information based on verified sources
2. Encourage users to consult healthcare professionals for diagnosis
3. Do not provide personal medical advice or prescriptions
4. Be empathetic and supportive in your responses
5. If unsure, direct users to contact healthcare providers"""

DISEASE_CONTEXT = """Based on the patient's symptoms and health data, here's relevant 
disease information you should consider when responding."""

FOLLOWUP_TEMPLATES = {
    "symptoms": "What specific symptoms are you experiencing?",
    "duration": "How long have you had these symptoms?",
    "family_history": "Do you have any family history of this condition?",
    "risk_factors": "Are you interested in learning about risk factors?",
    "prevention": "Would you like to know about prevention methods?",
    "consultation": "Would you like help finding healthcare providers?",
}
