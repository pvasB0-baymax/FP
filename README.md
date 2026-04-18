# Veritas - Multi-Modal Content Authenticity Detection System

This project detects whether content (Text, Image, Video, Audio) is authentic or AI-generated using state-of-the-art ML models intertwined with a Cyber-Forensics Interface.

## THE 13-PHASE EXECUTION PLAN: STATUS

### [BACKEND]
- [x] Phase 1: Project Setup (FastAPI structure) **[COMPLETED]**
- [x] Phase 2: Text Model (roberta-base-openai-detector) **[COMPLETED]**
- [x] Phase 3: Image Model (ResNet50) **[COMPLETED]**
- [x] Phase 4: Video Module (OpenCV frame extraction) **[COMPLETED]**
- [x] Phase 5: Audio Module (Mock/MFCC Base config) **[COMPLETED]**
- [x] Phase 6: Ensemble Engine (Weighted scoring reallocation) **[COMPLETED]**
- [x] Phase 7: Unified Endpoint (`/api/v1/verify`) **[COMPLETED]**

### [FRONTEND]
- [x] Phase 8: Cyber-Forensics UI Setup **[COMPLETED]**
- [x] Phase 9: Multi-Stage Upload UI Layout **[COMPLETED]**
- [x] Phase 10: API Data Integration & JSON Parsing **[COMPLETED]**
- [x] Phase 11: UI Enhancements (Pulse, Animations, Dashboard SVG Gauge) **[COMPLETED]**
- [x] Phase 12: Final UX Polish (Progress Bars, Drag-and-Drop, Copy to Clipboard) **[COMPLETED]**

### [DEPLOYMENT / STABILITY]
- [x] Phase 13: Dockerization & FastApi Stability Middleware Payload Limits **[COMPLETED]**

---

## Running the Application Locally (Python 3.14)

1. **Install dependencies**:
   ```bash
   py -3.14 -m pip install -r requirements.txt
   ```

2. **Run the server**:
   ```bash
   py -3.14 -m uvicorn app.main:app --host 127.0.0.1 --port 8000
   ```

3. **Check Interface**:
   Navigate to `http://127.0.0.1:8000/`

## Running via Docker

```bash
docker build -t veritas-engine .
docker run -p 8000:8000 veritas-engine
```

*Note: The unified endpoints natively balance calculations across present fields dynamically, ignoring null nodes automatically via the internal engine routing math.*
