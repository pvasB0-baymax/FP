from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.models.text_model import text_model_instance

router = APIRouter()

class TextRequest(BaseModel):
    text: str

class TextResponse(BaseModel):
    prediction: str
    confidence: float
    modality: str

@router.post("/predict/text", response_model=TextResponse)
async def predict_text(request: TextRequest):
    if not request.text or len(request.text.strip()) == 0:
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    
    try:
        result = text_model_instance.predict(request.text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
