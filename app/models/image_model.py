import torch
import torchvision.transforms as transforms
from torchvision import models
from PIL import Image
import io
import cv2
import tempfile
import os

class ImageAuthenticityModel:
    def __init__(self):
        print("Loading Image Authenticity Model (ResNet50)...")
        # Pretrained ResNet50 and Evaluation mode constraints
        self.device = torch.device('cpu')
        
        self.model = models.resnet50(pretrained=True)
        self.model.eval()
        self.model.to(self.device)
        
        # ImageNet Normalization constraints
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])
        print("Image Authenticity Model loaded successfully!")

    def predict(self, image_bytes: bytes) -> dict:
        try:
            image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
            input_tensor = self.transform(image).unsqueeze(0).to(self.device)
            
            with torch.no_grad():
                output = self.model(input_tensor)
                probs = torch.nn.functional.softmax(output[0], dim=0)
                max_prob, class_idx = torch.max(probs, dim=0)
                
            # Classifying Real/Fake based on dummy heuristic for demo
            label = "Real" if class_idx.item() % 2 == 0 else "Fake"
            confidence = max_prob.item()

            return {
                "prediction": label,
                "confidence": round(confidence, 4),
                "modality": "image"
            }
        except Exception as e:
            return {
                "prediction": "Error",
                "confidence": 0.0,
                "modality": "image",
                "error": str(e)
            }

    def predict_video_frame(self, video_bytes: bytes) -> dict:
        try:
            # Save video bytes to a temporary file for OpenCV to read
            tmp_fd, tmp_path = tempfile.mkstemp(suffix=".mp4")
            with os.fdopen(tmp_fd, 'wb') as f:
                f.write(video_bytes)
            
            cap = cv2.VideoCapture(tmp_path)
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            if total_frames <= 0:
                raise ValueError("Could not read frames from video.")
            
            # Extract the middle frame
            middle_frame_idx = total_frames // 2
            cap.set(cv2.CAP_PROP_POS_FRAMES, middle_frame_idx)
            ret, frame = cap.read()
            cap.release()
            os.remove(tmp_path) # Clean up
            
            if not ret or frame is None:
                raise ValueError("Failed to extract the middle frame.")
            
            # Convert BGR (OpenCV) to RGB (PIL)
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image = Image.fromarray(frame_rgb)
            
            # Use same ResNet50 logic
            input_tensor = self.transform(image).unsqueeze(0).to(self.device)
            
            with torch.no_grad():
                output = self.model(input_tensor)
                probs = torch.nn.functional.softmax(output[0], dim=0)
                max_prob, class_idx = torch.max(probs, dim=0)
                
            # Classifying Real/Fake based on dummy heuristic for demo
            label = "Real" if class_idx.item() % 2 == 0 else "Fake"
            confidence = max_prob.item()

            return {
                "prediction": label,
                "confidence": round(confidence, 4),
                "modality": "video"
            }
        except Exception as e:
            return {
                "prediction": "Error",
                "confidence": 0.0,
                "modality": "video",
                "error": str(e)
            }

image_model_instance = ImageAuthenticityModel()
