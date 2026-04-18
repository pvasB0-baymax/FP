from fastapi import APIRouter, File, UploadFile, HTTPException
from app.models.image_model import image_model_instance

router = APIRouter()

@router.post("/predict/image")
async def predict_image(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File provided is not an image.")
    
    try:
        contents = await file.read()
        if not contents:
            raise HTTPException(status_code=400, detail="Image file is empty.")
            
        result = image_model_instance.predict(contents)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
