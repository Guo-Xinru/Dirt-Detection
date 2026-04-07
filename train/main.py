from ultralytics import YOLO
import os


def train():
    # To fine-tune from a checkpoint, replace "yolo11l.pt" with the path to your .pt file.
    # "yolo11l.pt" will be auto-downloaded by ultralytics on first run.
    model = YOLO("yolo11l.pt")
    model.train(
        data="dataset.yaml",
        imgsz=832,
        batch=4,
        epochs=100,
        name="dirt_detection",
        augment=True,
        optimizer="AdamW",
        patience=10,
        half=True,
    )


if __name__ == "__main__":
    os.environ["WANDB_MODE"] = "online"       # enable online experiment tracking
    os.environ["WANDB_LOG_MODEL"] = "true"    # automatically upload best.pt to W&B

    train()


# Experiment history:
# dirt11.3: yolo11n.pt, augment=True
# dirt11.4: yolo11m.pt, augment=True