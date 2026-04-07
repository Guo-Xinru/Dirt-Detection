# Dirt Detection

A robotic vacuum dirt detection system using YOLOv11 object detection to identify dirt spots and office items on the floor.

> For model training and dataset setup, see [train/README.md](train/README.md).

## Project Structure

```
DirtDetection/
├── train/                        # Training scripts and dataset config
│   ├── main.py                   # YOLOv11 training script
│   ├── dataset.yaml              # Dataset paths and class definitions
│   └── README.md                 # Training reproduction guide
├── yolo_detection_app/           # Web application
│   ├── backend/                  # FastAPI inference server
│   │   ├── main.py
│   │   ├── requirements.txt
│   │   └── models/               # Place best.pt here (see step 3)
│   └── frontend/
│       └── index.html            # Vue.js web interface
└── figure/
    └── web.png

```

---

# Dirt Detection Web

## 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/DirtDetection.git
```

## 2. Install dependencies

Create and activate a Python environment, then install requirements:

```bash
cd DirtDetection/yolo_detection_app/backend
pip install -r requirements.txt
```

## 3. Download the pretrained weights

Download best.pt from:
[Link](https://drive.google.com/file/d/1CWaPlqc5bQzmG5AcytXAoSY85NysyihZ/view?usp=sharing)

## 4. Place the weights

Copy `best.pt` into
`yolo_detection_app/backend/models/best.pt`

## 5. Start the backend

```bash
cd yolo_detection_app/backend
python main.py
```

If everything is set up correctly, you’ll see:

```
Model loaded successfully
Uvicorn running on http://127.0.0.1:8001 (Press CTRL+C to quit)
```

## 6. Launch the frontend

Open `index.html` in the `yolo_detection_app/frontend` folder with Browser.

## 7. Use the web

- When the top-right status shows “backend connected”, the backend is ready.
- You can see the upload interface.
- Select an image to detect dirt and office items.

![](./figure/web.png)
