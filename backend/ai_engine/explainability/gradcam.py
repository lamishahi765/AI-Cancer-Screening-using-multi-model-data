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

from ai_engine.training.model import CancerCNN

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
    "glioma",
    "meningioma",
    "notumor",
    "pituitary"
]

# =========================================
# MODEL PATH
# =========================================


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
print("EXISTS:", os.path.exists(MODEL_PATH))

# =========================================
# LOAD MODEL
# =========================================

model = CancerCNN(
    num_classes=len(classes)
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
# IMAGE TRANSFORM
# =========================================

transform = transforms.Compose([

    transforms.Resize((224, 224)),

    transforms.ToTensor(),
])

# =========================================
# GENERATE HEATMAP
# =========================================

def generate_gradcam(image_path):

    # ==============================
    # LOAD IMAGE
    # ==============================

    image = Image.open(
        image_path
    ).convert("RGB")

    image = image.resize(
        (224, 224)
    )

    image_np = np.array(
        image
    ).astype(np.float32) / 255.0

    input_tensor = transform(
        image
    ).unsqueeze(0).to(device)

    # ==============================
    # GRADCAM
    # ==============================

    cam = GradCAM(
        model=model,
        target_layers=[target_layer]
    )

    grayscale_cam = cam(
        input_tensor=input_tensor
    )[0]

    # ==============================
    # OVERLAY
    # ==============================

    visualization = show_cam_on_image(
        image_np,
        grayscale_cam,
        use_rgb=True
    )

    # ==============================
    # SAVE RESULT
    # ==============================

    output_dir = os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "../../uploads"
        )
    )

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    filename = (
        f"gradcam_{os.path.basename(image_path)}"
    )

    output_path = os.path.join(
        output_dir,
        filename
    )

    cv2.imwrite(
        output_path,
        cv2.cvtColor(
            visualization,
            cv2.COLOR_RGB2BGR
        )
    )

    # ==============================
    # RETURN RELATIVE PATH
    # ==============================

    return f"uploads/{filename}"