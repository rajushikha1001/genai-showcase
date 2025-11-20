# backend/app/routers/audio.py
from fastapi import APIRouter, UploadFile
from pydub import AudioSegment

router = APIRouter()

@router.post("/transcribe")
async def transcribe(file: UploadFile):
    audio = AudioSegment.from_file(io.BytesIO(await file.read()))
    # Placeholder: call your chosen ASR model
    text = "Transcribed placeholder."
    return {"text": text}
