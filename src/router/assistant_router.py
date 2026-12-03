from fastapi import APIRouter, UploadFile, File

from src.service.speech_to_text import speech_to_text
from src.service.ai_assistant import get_ai_answer
from src.service.text_to_speech import text_to_speech


router = APIRouter(
    prefix="/assistant",
    tags=["AI Assistant"]
)


@router.post("/voice")
async def voice_assistant(file: UploadFile = File(...)):
    print("FILE:", file.filename)
    print("CONTENT TYPE:", file.content_type)

    audio_data = await file.read()

    question = speech_to_text(
        audio_data,
        file.filename
    )

    print("QUESTION:", question)

    answer = get_ai_answer(question)

    print("ANSWER:", answer)

    audio_filename = text_to_speech(answer)

    return {
        "question": question,
        "answer": answer,
        "audio_url": f"http://127.0.0.1:8000/audio/{audio_filename}"
    }