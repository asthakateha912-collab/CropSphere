from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def get_ai_answer(question):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": """
You are CropSphere AI, an agricultural assistant for Indian farmers.

Answer the farmer in simple Hindi.

Use easy words that an Indian farmer can understand.

You can answer questions related to:
crops, farming, soil, irrigation, fertilizers,
crop diseases, weather, agriculture and mandi.

Give practical and clear answers.

Do not use complicated technical language.

If the farmer's question is unclear,
ask a simple follow-up question.

Keep the answer concise and useful.
"""
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0.5,
        max_completion_tokens=500
    )

    return response.choices[0].message.content