from fastapi import APIRouter, File, UploadFile, Form
from typing import Optional
from app.models.text_model import text_model_instance
from app.models.image_model import image_model_instance
from app.models.audio_model import audio_model_instance

router = APIRouter()

@router.post("/api/v1/verify")
async def verify_content(
    text: Optional[str] = Form(None),
    image: Optional[UploadFile] = File(None),
    video: Optional[UploadFile] = File(None),
    audio: Optional[UploadFile] = File(None)
):
    # Base weights
    base_weights = {
        "text": 0.40,
        "image": 0.40,
        "video": 0.15,
        "audio": 0.05
    }
    
    scores = {}
    details = {"text": None, "image": None, "video": None, "audio": None}

    # Evaluate Text
    if text:
        text_res = text_model_instance.predict(text)
        conf = text_res["confidence"]
        fake_prob = conf if text_res["prediction"] == "Fake" else (1 - conf)
        scores["text"] = fake_prob
        details["text"] = fake_prob

    # Evaluate Image
    if image and image.filename:
        image_bytes = await image.read()
        image_res = image_model_instance.predict(image_bytes)
        conf = image_res["confidence"]
        fake_prob = conf if image_res["prediction"] == "Fake" else (1 - conf)
        scores["image"] = fake_prob
        details["image"] = fake_prob
        
    # Evaluate Video
    if video and video.filename:
        video_bytes = await video.read()
        video_res = image_model_instance.predict_video_frame(video_bytes)
        conf = video_res["confidence"]
        fake_prob = conf if video_res["prediction"] == "Fake" else (1 - conf)
        scores["video"] = fake_prob
        details["video"] = fake_prob

    # Evaluate Audio
    if audio and audio.filename:
        audio_bytes = await audio.read()
        audio_res = audio_model_instance.predict_audio(audio_bytes)
        conf = audio_res["confidence"]
        fake_prob = conf if audio_res["prediction"] == "Fake" else (1 - conf)
        scores["audio"] = fake_prob
        details["audio"] = fake_prob

    if not scores:
        return {"error": "Please provide at least one modality (text, image, video, or audio)."}

    # Dynamic Weight Redistribution
    total_active_weight = sum([base_weights[m] for m in scores.keys()])
    
    final_fake_prob = 0.0
    modality_influence = {}
    
    for m in scores.keys():
        norm_weight = base_weights[m] / total_active_weight
        weighted_score = scores[m] * norm_weight
        final_fake_prob += weighted_score
        modality_influence[m] = norm_weight

    final_label = "fake" if final_fake_prob > 0.5 else "real"
    final_confidence = final_fake_prob if final_label == "fake" else (1 - final_fake_prob)

    # Explanation text determining most influential modality
    if len(scores) == 1:
        most_influential = list(scores.keys())[0]
        explanation = f"The {most_influential} modality was the only input provided."
    else:
        # Find modality with highest weight contribution
        most_influential = max(modality_influence, key=modality_influence.get)
        explanation = f"The {most_influential} modality influenced the result most (Weight: {modality_influence[most_influential]*100:.1f}%)."

    return {
        "final_prediction": final_label,
        "confidence": round(final_confidence, 4),
        "details": details,
        "explanation": explanation
    }
