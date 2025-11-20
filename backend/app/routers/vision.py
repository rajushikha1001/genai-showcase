# backend/app/routers/vision.py
from fastapi import APIRouter, UploadFile
from PIL import Image
import io

router = APIRouter()

@router.post("/caption")
async def caption_image(file: UploadFile):
    img = Image.open(io.BytesIO(await file.read()))
    # Placeholder: call your chosen vision-caption model
    caption = "A placeholder caption for the uploaded image."
    return {"caption": caption}
