from transformers import pipeline
from PIL import Image

# Load Model
classifier = pipeline('image-classification', model="google/efficientnet-b0")

# Run Inference
image_path = "9512864L.png" # Grade 4 Knee Osteoarthritis Severity (DOI: 10.17632/56rmx5bjcr.1)
results = classifier(image_path)

# Display Results
print("Top predictions:")
for r in results:
    print(f"{r['label']}: {r['score']:.4f}")