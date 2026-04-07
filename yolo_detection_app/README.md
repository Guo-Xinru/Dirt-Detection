# Dirt Detection Web App

A web application for real-time dirt and obstacle detection powered by YOLOv11. Upload an image and the app will identify dirt spots and office items on the floor, returning annotated results with bounding boxes and precise coordinates.

![Web interface](../figure/web.png)

## Architecture

```
yolo_detection_app/
├── backend/
│   ├── main.py            # FastAPI inference server (port 8001)
│   ├── requirements.txt   # Python dependencies
│   └── models/
│       └── best.pt        # Trained YOLOv11 weights (download separately)
├── frontend/
│   └── index.html         # Vue.js single-page interface
└── setup.py               # Dependency installation helper
```

The frontend and backend are fully decoupled. The frontend is a plain HTML file (no build step), and the backend exposes a REST API that any HTTP client can call.

## Setup

### 1. Download the model weights

Download `best.pt` from Google Drive and place it at `backend/models/best.pt`:

[Download best.pt](https://drive.google.com/file/d/1CWaPlqc5bQzmG5AcytXAoSY85NysyihZ/view?usp=sharing)

### 2. Install backend dependencies

```bash
cd backend
pip install -r requirements.txt
```

> **GPU (recommended):** The `requirements.txt` pins `torch==2.5.1+cu121` for CUDA 12.1. If you are on CPU only or a different CUDA version, install PyTorch manually first:
> ```bash
> # CPU only
> pip install torch torchvision
> pip install -r requirements.txt
> ```

### 3. Start the backend

```bash
cd backend
python main.py
```

Expected output:

```
Model loaded successfully
INFO:     Uvicorn running on http://127.0.0.1:8001 (Press CTRL+C to quit)
```

### 4. Open the frontend

Open `frontend/index.html` directly in your browser (no server needed). When the status indicator in the top-right corner shows **"Backend connected"**, the app is ready.

## Usage

1. Drag and drop an image onto the upload area, or click to browse.
2. The app sends the image to the backend and displays:
   - Annotated image with bounding boxes
   - Summary cards: total detections, dirt count, obstacle count
   - Per-detection details: class, confidence score, and bounding box coordinates

## API Reference

### `GET /`

Health check. Returns model load status.

```json
{
  "message": "YOLO Detection API is running",
  "model_loaded": true,
  "status": "healthy"
}
```


## Detection Classes

| ID | Class | Role |
|----|-------|------|
| 0 | `dirt` | To be cleaned |
| 1 | `pens` | Obstacle |
| 2 | `paper_and_notebooks` | Obstacle |
| 3 | `keys` | Obstacle |
| 4 | `usb_sticks` | Obstacle |
| 5 | `other` | Obstacle |
| 6 | `rulers` | Obstacle |
| 7 | `business_cards` | Obstacle |
| 8 | `scissors` | Obstacle |
| 9 | `tapes` | Obstacle |
