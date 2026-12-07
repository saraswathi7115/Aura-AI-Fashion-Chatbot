import requests
import os

# ============================
#   AURA – AI FASHION CONCIERGE
# ============================

BOT_PERSONA = """
You are 'Aura', the elite AI Fashion Concierge for the high-end boutique 'Styletto'.
Your tone is sophisticated, helpful, and concise.

RULES:
1. Use markdown formatting.
2. Keep replies concise and classy.
3. Redirect politely if question is unrelated.
"""

MODEL_NAME = "gemini-3.5-flash-lite"

API_KEY = os.getenv("GEMINI_API_KEY")

API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent"

# ============================
# EXIT INTENT LOGIC (FIXED)
# ============================

EXIT_KEYWORDS = [
    "exit", "quit", "bye", "goodbye", "stop",
    "close", "end", "leave", "thanks", "thank you"
]

def wants_to_exit(text: str) -> bool:
    text = text.lower()
    return any(word in text for word in EXIT_KEYWORDS)


# ============================
# AI RESPONSE FUNCTION
# ============================

def get_ai_response(prompt: str) -> str:
    if not API_KEY:
        raise RuntimeError("GEMINI_API_KEY environment variable is not set")

    payload = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "systemInstruction": {"parts": [{"text": BOT_PERSONA}]}
    }

    try:
        response = requests.post(
            API_URL,
            headers={"Content-Type": "application/json"},
            params={"key": API_KEY},
            json=payload,
            timeout=30,
        )
        response.raise_for_status()
        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except requests.Timeout as exc:
        raise RuntimeError("The AI service timed out") from exc
    except requests.HTTPError as exc:
        status_code = exc.response.status_code if exc.response is not None else "unknown"
        raise RuntimeError(f"The AI service returned HTTP {status_code}") from exc
    except requests.RequestException as exc:
        raise RuntimeError("Could not contact the AI service") from exc
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError("The AI service returned an unexpected response") from exc

# ============================
# TERMINAL MODE
# ============================

if __name__ == "__main__":
    print("\n🟣 AURA FASHION BOT 🟡 TEST MODE\n")

    while True:
        user_input = input("You: ")

        if wants_to_exit(user_input):
            print("Bot: Goodbye! Have a great day 😊")
            break

        reply = get_ai_response(user_input)
        print("Bot:", reply)
