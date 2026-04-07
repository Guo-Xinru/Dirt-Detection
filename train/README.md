# Training — Dirt Detection

This folder contains the scripts and configuration needed to retrain the YOLOv11 model from scratch or fine-tune it on new data.

## Files

| File | Description |
|------|-------------|
| `main.py` | Training script (YOLOv11 + W&B logging) |
| `dataset.yaml` | Dataset configuration (paths + 10 class names) |

---

## 1. Install dependencies

Create and activate a Python environment (Python 3.10+ recommended), then install the required packages:

```bash
pip install ultralytics wandb
```

> `ultralytics` includes YOLOv11. You do **not** need to clone the YOLOv11 repository separately.

---

## 2. Prepare the dataset

Your dataset should follow the standard YOLO format:

```
datasets/
├── images/
│   ├── train/
│   ├── val/
│   └── test/
└── labels/
    ├── train/
    ├── val/
    └── test/
```

Edit `dataset.yaml` and update the `path` field to point to your local dataset root:

```yaml
path: /your/path/to/datasets   # <-- change this
train: images/train
val:   images/val
test:  images/test
```

### Class definitions

| ID | Name | Description |
|----|------|-------------|
| 0 | `dirt` | Dirt spots (primary detection target) |
| 1 | `pens` | Pens |
| 2 | `paper_and_notebooks` | Paper and notebooks |
| 3 | `keys` | Keys |
| 4 | `usb_sticks` | USB sticks |
| 5 | `other` | Other miscellaneous items |
| 6 | `rulers` | Rulers |
| 7 | `business_cards` | Business cards |
| 8 | `scissors` | Scissors |
| 9 | `tapes` | Tapes |

---

## 3. (Optional) Download a pretrained checkpoint

If you want to fine-tune from an existing checkpoint instead of training from scratch, update the model path in `main.py` line 8:

```python
# Fine-tune from a checkpoint:
model = YOLO("path/to/your/checkpoint.pt")

# Or train from scratch using the official YOLOv11l weights:
model = YOLO("yolo11l.pt")   # auto-downloaded on first run
```

---

## 4. (Optional) Set up Weights & Biases

The training script uses W&B for experiment tracking. Log in before training:

```bash
wandb login
```

To disable W&B and train offline:

```python
# In main.py, change:
os.environ["WANDB_MODE"] = "offline"
```

---

## 5. Run training

```bash
cd train
python main.py
```

Training results (weights, metrics, plots) will be saved to `runs/detect/<name>/`.  
The best model weights will be at `runs/detect/<name>/weights/best.pt`.

---

## Training configuration summary

| Parameter | Value | Notes |
|-----------|-------|-------|
| Model | YOLOv11l | Large variant, ~49M parameters |
| Image size | 832×832 | Higher than default 640, better for small objects |
| Batch size | 4 | Adjust based on available GPU memory |
| Epochs | 100 | With early stopping (patience=10) |
| Optimizer | AdamW | Adaptive weight decay |
| Augmentation | Enabled | Mosaic, flip, color jitter, etc. |
| Mixed precision | FP16 | Reduces memory usage and speeds up training |
