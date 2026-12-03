
from transformers import pipeline
from PIL import Image

model_id = "kimcomehome/plantvillage-vit-leaf-disease"

classifier = pipeline(
    "image-classification",
    model=model_id
)

image_path = "leaf.jpg"

image = Image.open(image_path)

results = classifier(image)

for result in results[:5]:
    print(
        "Disease:",
        result["label"],
        "| Confidence:",
        round(result["score"] * 100, 2),
        "%"
    )

