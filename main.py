# main.py

import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# -----------------------------
# Groq Setup
# -----------------------------
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
model_name = "llama-3.3-70b-versatile"


# -----------------------------
# AI FUNCTION (STEP 7)
# -----------------------------
def generate_ai_response(task):
    completion = client.chat.completions.create(
        model=model_name,
        messages=[
            {
                "role": "user",
                "content": task
            }
        ]
    )

    return completion.choices[0].message.content


# -----------------------------
# OPTIONAL TEST (ignore in FastAPI)
# -----------------------------
if __name__ == "__main__":
    task = input("Enter your task: ")
    print(generate_ai_response(task))