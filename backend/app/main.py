from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Sudoku Solver API is running!"}

from pathlib import Path
import cv2

BASE_DIR = Path(__file__).resolve().parent.parent
image_path = BASE_DIR / "uploads" / "lockbg.jpg"

img = cv2.imread(str(image_path))

if img is None:
    print("Failed to load image")
else:
    print("Image loaded successfully!")
    print("Shape:", img.shape)