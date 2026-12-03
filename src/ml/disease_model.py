
from transformers import pipeline
from PIL import Image

MODEL_ID = "kimcomehome/plantvillage-vit-leaf-disease"

classifier = pipeline(
    "image-classification",
    model=MODEL_ID
)

def predict_disease(image: Image.Image):
    results = classifier(image)

    best_result = results[0]

    return {
        "disease": best_result["label"],
        "confidence": round(best_result["score"] * 100, 2)
    }

