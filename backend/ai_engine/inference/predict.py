import os
import torch
from PIL import Image

from ai_engine.training.model import CancerCNN
from ai_engine.training.preprocess import transform

# ======================================
# DEVICE
# ======================================

device = torch.device(
    "cuda"
    if torch.cuda.is_available()
    else "cpu"
)

print("Using Device:", device)

# ======================================
# CLASSES
# ======================================

classes = [
    "glioma",
    "meningioma",
    "notumor",
    "pituitary"
]

# ======================================
# MODEL
# ======================================

model = CancerCNN(
    num_classes=len(classes)
)

# ======================================
# MODEL PATH
# ======================================

BASE_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "best_model.pth"
)

print("MODEL PATH:", MODEL_PATH)
print(
    "MODEL EXISTS:",
    os.path.exists(MODEL_PATH)
)

# ======================================
# LOAD MODEL WEIGHTS
# ======================================

model.load_state_dict(
    torch.load(
        MODEL_PATH,
        map_location=device
    )
)

model.to(device)

model.eval()

print("AI MODEL LOADED SUCCESSFULLY")

# ======================================
# PREDICT FUNCTION
# ======================================

def predict_image(image_path):

    image = Image.open(
        image_path
    ).convert("RGB")

    image = transform(image)

    image = image.unsqueeze(0)

    image = image.to(device)

    with torch.no_grad():

        outputs = model(image)

        probabilities = torch.softmax(
            outputs,
            dim=1
        )

        confidence, predicted = torch.max(
            probabilities,
            1
        )

    predicted_class = classes[
        predicted.item()
    ]

    confidence_score = round(
        confidence.item() * 100,
        2
    )

    return {
        "prediction": predicted_class,
        "confidence": confidence_score
    }