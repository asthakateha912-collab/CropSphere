from gtts import gTTS
import os
import uuid


def text_to_speech(text):
    os.makedirs("audio", exist_ok=True)

    filename = f"{uuid.uuid4()}.mp3"

    filepath = os.path.join("audio", filename)

    speech = gTTS(
        text=text,
        lang="hi"
    )

    speech.save(filepath)

    return filename