import os
from groq import Groq

def _client():
    key = os.getenv("GROQ_API_KEY", "").strip()
    return Groq(api_key=key) if key else None

def get_hint(case):
    client = _client()
    if client:
        try:
            response = client.chat.completions.create(
                model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
                messages=[
                    {"role": "system", "content": "You are a friendly puzzle-game hint assistant. Give one brief, spoiler-free hint. Keep the mystery non-graphic and age-appropriate."},
                    {"role": "user", "content": f"Case: {case['story']} Evidence: {case['evidence']}. Give one hint for the puzzle: {case['puzzle']}"}
                ],
                temperature=0.5,
                max_tokens=100
            )
            return response.choices[0].message.content.strip()
        except Exception:
            pass
    return "Demo Hint: Compare the times in the evidence. Look for a detail that does not match the official schedule."

def ask_detective(case, question):
    client = _client()
    if client:
        try:
            response = client.chat.completions.create(
                model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
                messages=[
                    {"role": "system", "content": "You are Detective AI in a family-friendly mystery puzzle game. Use only the case information provided. Do not reveal the complete solution unless the player asks directly. Be concise and helpful."},
                    {"role": "user", "content": f"Case: {case['story']}\nSuspects: {case['suspects']}\nEvidence: {case['evidence']}\nPlayer question: {question}"}
                ],
                temperature=0.6,
                max_tokens=180
            )
            return response.choices[0].message.content.strip(), False
        except Exception:
            return "The AI service is temporarily unavailable. Try comparing the timeline clues.", True
    return "Demo Detective: Start with the timeline. Which clue records what happened, and which clue records what was scheduled?", True
