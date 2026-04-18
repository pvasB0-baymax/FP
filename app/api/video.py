from fastapi import APIRouter, File, UploadFile, HTTPException
from app.models.video_model import video_model_instance
import shutil
import tempfile
import os

router = APIRouter()

@router.post("/predict/video")
async def predict_video(file: UploadFile = File(...)):
    if not file.content_type.startswith("video/"):
        raise HTTPException(status_code=400, detail="File provided is not a video.")
    
    # Save the uploaded video to a temporary file temporarily for cv2 to read
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp:
            shutil.copyfileobj(file.file, tmp)
            tmp_path = tmp.name
        
        result = video_model_instance.predict(tmp_path)
        
        # Clean up
        os.remove(tmp_path)
        return result
    except Exception as e:
        if 'tmp_path' in locals() and os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise HTTPException(status_code=500, detail=str(e))
