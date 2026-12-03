from groq import Groq
from dotenv import load_dotenv
import os
import io

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def speech_to_text(audio_data, filename):
    audio_file = io.BytesIO(audio_data)
    audio_file.name = filename

    result = client.audio.transcriptions.create(
        file=audio_file,
        model="whisper-large-v3-turbo",
        language="hi",
        response_format="json",
        temperature=0
    )

    return result.text