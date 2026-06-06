import os
import cv2
import torch
import numpy as np

from PIL import Image

from torchvision import transforms

from pytorch_grad_cam import GradCAM

from pytorch_grad_cam.utils.image import (
    show_cam_on_image
)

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
# LOAD MODEL
# =========================================

model = LungCancerCNN(
    num_classes=len(classes)
)

MODEL_PATH = os.path.abspath(

    os.path.join(

        os.path.dirname(__file__),

        "../models/lung_model.pth"
    )
)

model.load_state_dict(

    torch.load(
        MODEL_PATH,
        map_location=device
    )
)

model.to(device)

model.eval()

# =========================================
# TARGET LAYER
# =========================================

target_layer = model.model.layer4[-1]

# =========================================
# TRANSFORM
# =========================================

transform = transforms.Compose([

    transforms.Resize((224, 224)),

    transforms.ToTensor(),
])

# =========================================
# GENERATE LUNG GRADCAM
# =========================================

def generate_lung_gradcam(image_path):

    image = Image.open(
        image_path
    ).convert("RGB")

    # ================================
    # RESIZE ORIGINAL IMAGE
    # IMPORTANT FIX
    # ================================

    resized_image = image.resize(
        (224, 224)
    )

    image_np = np.array(
        resized_image
    ) / 255.0

    input_tensor = transform(
        image
    ).unsqueeze(0).to(device)

    cam = GradCAM(

        model=model,

        target_layers=[target_layer]
    )

    grayscale_cam = cam(
        input_tensor=input_tensor
    )[0]

    visualization = show_cam_on_image(

        image_np,

        grayscale_cam,

        use_rgb=True
    )

    output_path = os.path.join(

        "uploads",

        "lung_heatmap.jpg"
    )

    cv2.imwrite(

        output_path,

        cv2.cvtColor(

            visualization,

            cv2.COLOR_RGB2BGR
        )
    )

    return output_path