# Document OCR System

**Extract text from document images with PaddleOCR — a FastAPI backend and a React frontend.**

Upload a scanned page, receipt or screenshot and get the recognised text back line by line. You can copy it, download it as `.txt` or `.json`, and revisit earlier scans from the history panel.

---

## Features

- **Drag-and-drop upload** for PNG, JPG/JPEG and WebP images, with an image preview.
- **PaddleOCR (PP-OCR)** text detection and recognition, including document unwarping and text-line orientation correction.
- **Results dashboard** showing line and word counts, with one-click copy and export to `.txt` / `.json`.
- **Scan history** saved in the browser (last 20 scans) — reload or delete past results.
- **Dark / light theme** and toast notifications.
- **REST API** with a health check, ready to run in Docker.

## Tech stack

| Layer | Technology |
| --- | --- |
| Frontend | React 19, Vite, lucide-react |
| Backend | Python 3.12, FastAPI, Uvicorn |
| OCR | PaddleOCR 3.7, PaddlePaddle 3.3 (CPU) |
| Deployment | Docker (backend), Vercel (frontend) |

## Project structure

```
Document-OCR-System/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI app + CORS
│   │   ├── api/routes/ocr.py       # POST /api/ocr/
│   │   ├── api/routes/health.py    # GET /health
│   │   └── services/ocr_service.py # PaddleOCR pipeline
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
└── frontend/
    ├── src/
    │   ├── App.jsx
    │   └── components/             # Dropzone, ImagePreview, ResultDashboard, HistorySidebar, ...
    └── package.json
```

## Getting started

### Backend

Requires **Python 3.12**.

```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate   |   macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

The OCR models (~180 MB) are downloaded automatically on the first run. API docs are available at http://127.0.0.1:8000/docs.

### Frontend

Requires **Node.js 20+**.

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173.

### Docker (backend)

```bash
cd backend
docker build -t document-ocr-backend .
docker run -p 7860:7860 -e ALLOWED_ORIGINS="http://localhost:5173" document-ocr-backend
```

The image downloads the OCR models at build time, so the first request is fast.

## Configuration

| Variable | Where | Default | Purpose |
| --- | --- | --- | --- |
| `VITE_API_URL` | Frontend (build time) | `http://127.0.0.1:8000` | Base URL of the backend API. |
| `ALLOWED_ORIGINS` | Backend | `http://localhost:5173` | Comma-separated list of frontend origins allowed by CORS. |
| `PORT` | Backend (Docker) | `7860` | Port Uvicorn listens on inside the container. |

## API

### `GET /health`

```json
{ "status": "ok" }
```

### `POST /api/ocr/`

Send the image as `multipart/form-data` with the field name `file`.

```bash
curl -X POST http://127.0.0.1:8000/api/ocr/ -F "file=@backend/tests/images/sample.png"
```

```json
{
  "filename": "sample.png",
  "text": [
    "The (quick) [brown] {fox} jumps!",
    "Over the $43,456.78 <lazy> #90 dog"
  ]
}
```

## Author

**Ashhad Ahmed Siddiqi**
[GitHub](https://github.com/Ashhad-Ahmed) · [LinkedIn](https://www.linkedin.com/in/ashhad-ahmed-siddiqi)
