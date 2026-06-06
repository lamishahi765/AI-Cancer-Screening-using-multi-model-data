import os

import torch

from PIL import Image

from torchvision import transforms

from ai_engine.training.lung_model import (
    LungCancerCNN
)

# =========================================
# DEVICE
# =========================================

device = torch.device(

    "cuda"

    if torch.cuda.is_available()

    else "cpu"
)

# =========================================
# CLASSES
# =========================================

classes = [

    "benign",

    "malignant",

    "adenocarcinoma",

    "large_cell_carcinoma",

    "normal",

    "squamous_cell_carcinoma"
]

# =========================================
# MODEL
# =========================================

model = LungCancerCNN(

    num_classes=len(classes)
)

# =========================================
# MODEL PATH
# =========================================

MODEL_PATH = os.path.abspath(

    os.path.join(

        os.path.dirname(__file__),

        "../models/lung_model.pth"
    )
)

# =========================================
# LOAD MODEL
# =========================================

model.load_state_dict(

    torch.load(

        MODEL_PATH,

        map_location=device
    )
)

model.to(device)

model.eval()

# =========================================
# IMAGE TRANSFORM
# =========================================

transform = transforms.Compose([

    transforms.Resize((224, 224)),

    transforms.ToTensor(),
])

# =========================================
# PREDICT FUNCTION
# =========================================

def predict_lung(image_path):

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

    # =====================================
    # RISK
    # =====================================

    if predicted_class in [

        "malignant",

        "adenocarcinoma",

        "large_cell_carcinoma",

        "squamous_cell_carcinoma"
    ]:

        risk = "High"

    elif predicted_class == "benign":

        risk = "Medium"

    else:

        risk = "Low"

    # =====================================
    # RETURN
    # =====================================

    return {

        "prediction":
            predicted_class,

        "confidence":
            confidence_score,

        "risk":
            risk
    }