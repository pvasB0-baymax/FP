from transformers import pipeline

class TextAuthenticityModel:
    def __init__(self):
        print("Loading Text Authenticity Model (HuggingFace Pipeline)...")
        # 512-token truncation via pipeline
        self.pipe = pipeline(
            "text-classification", 
            model="roberta-base-openai-detector", 
            device=-1, 
            truncation=True, 
            max_length=512
        )
        print("Text Authenticity Model loaded successfully!")

    def predict(self, text: str) -> dict:
        if not text.strip():
            return {"prediction": "Unknown", "confidence": 0.0, "modality": "text"}
        
        results = self.pipe(text)
        top_result = results[0] if isinstance(results, list) and not isinstance(results[0], list) else results[0][0]
        
        label = top_result['label']
        confidence = top_result['score']
        
        return {
            "prediction": label,
            "confidence": round(confidence, 4),
            "modality": "text"
        }

text_model_instance = TextAuthenticityModel()
