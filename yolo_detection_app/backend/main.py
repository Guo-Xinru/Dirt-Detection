from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from ultralytics import YOLO
import os
import base64
import cv2
import numpy as np
from io import BytesIO
from PIL import Image
from contextlib import asynccontextmanager
import asyncio
import functools
from concurrent.futures import ThreadPoolExecutor

# Global variables
model = None
executor = ThreadPoolExecutor(max_workers=1)  # Create thread pool

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifecycle management"""
    global model
    print("🚀 Starting application...")
    
    if os.path.exists("models/best.pt"):
        model = YOLO("models/best.pt")
        print("✅ Model loaded successfully")
    elif os.path.exists("best.pt"):
        model = YOLO("best.pt")
        print("✅ Model loaded successfully")
    else:
        print("❌ Model file not found")
    
    yield
    print("📴 Shutting down application...")

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "*"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def run_yolo_prediction(image_array):
    """Run YOLO prediction synchronously to avoid async conflicts"""
    try:
        # Use save=False to avoid file saving issues
        results = model(image_array, save=False, verbose=False, iou=0.3, conf=0.5)
        return results
    except Exception as e:
        print(f"YOLO prediction error: {e}")
        return None

@app.get("/")
async def root():
    return {
        "message": "YOLO Detection API is running", 
        "model_loaded": model is not None,
        "status": "healthy"
    }

@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    if model is None:
        return {"success": False, "error": "Model not loaded"}
    
    try:
        if not file.content_type.startswith('image/'):
            return {"success": False, "error": "Please upload an image file"}
        
        contents = await file.read()
        print(f"Received file: {file.filename}, size: {len(contents)} bytes")
        
        # Process image using PIL
        image = Image.open(BytesIO(contents))
        image_array = np.array(image)
        
        # Run YOLO prediction in thread pool to avoid async conflicts
        loop = asyncio.get_event_loop()
        results = await loop.run_in_executor(
            executor, 
            run_yolo_prediction, 
            image_array
        )
        
        if results is None:
            return {"success": False, "error": "Model prediction failed"}
        
        # Process detection results
        detections = []
        if results[0].boxes is not None:
            boxes = results[0].boxes
            for i in range(len(boxes)):
                detection = {
                    "class_id": int(boxes.cls[i]),
                    "class_name": results[0].names[int(boxes.cls[i])],
                    "confidence": float(boxes.conf[i]),
                    "bbox": {
                        "x1": float(boxes.xyxy[i][0]),
                        "y1": float(boxes.xyxy[i][1]),
                        "x2": float(boxes.xyxy[i][2]),
                        "y2": float(boxes.xyxy[i][3])
                    }
                }
                detections.append(detection)
        
        # Count statistics for each class
        class_counts = {}
        for det in detections:
            class_name = det["class_name"]
            class_counts[class_name] = class_counts.get(class_name, 0) + 1
        
        # Generate annotated image in thread pool
        def generate_annotated_image():
            try:
                annotated_image = results[0].plot()  # returns RGB format
                annotated_image_bgr = cv2.cvtColor(annotated_image, cv2.COLOR_RGB2BGR)  # convert to BGR for OpenCV
                _, buffer = cv2.imencode('.jpg', annotated_image_bgr, [cv2.IMWRITE_JPEG_QUALITY, 85])
                return base64.b64encode(buffer).decode('utf-8')
            except Exception as e:
                print(f"Image annotation failed: {e}")
                return None
        
        img_base64 = await loop.run_in_executor(executor, generate_annotated_image)
        
        print(f"Detection completed: {len(detections)} objects detected")
        
        response_data = {
            "success": True,
            "total_detections": len(detections),
            "class_counts": class_counts,
            "detections": detections,
            "message": f"Detection completed! Found {len(detections)} objects"
        }
        
        if img_base64:
            response_data["annotated_image_base64"] = img_base64
        
        return response_data
        
    except Exception as e:
        print(f"Detection process error: {str(e)}")
        return {"success": False, "error": f"Detection failed: {str(e)}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001, reload=False)
