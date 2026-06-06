import torch
import torch.nn as nn
import torch.optim as optim

from torchvision import datasets
from torch.utils.data import DataLoader

from preprocess import transform

from lung_model import LungCancerCNN

# ==========================
# DEVICE
# ==========================

device = torch.device(
    "cuda"
    if torch.cuda.is_available()
    else "cpu"
)

# ==========================
# DATASETS
# ==========================

train_dataset = datasets.ImageFolder(
    "../datasets/lung_ct/Data/train",
    transform=transform
)

valid_dataset = datasets.ImageFolder(
    "../datasets/lung_ct/Data/valid",
    transform=transform
)

test_dataset = datasets.ImageFolder(
    "../datasets/lung_ct/Data/test",
    transform=transform
)

train_loader = DataLoader(
    train_dataset,
    batch_size=16,
    shuffle=True
)

valid_loader = DataLoader(
    valid_dataset,
    batch_size=16
)

test_loader = DataLoader(
    test_dataset,
    batch_size=16
)

# ==========================
# MODEL
# ==========================

model = LungCancerCNN(
    num_classes=6
).to(device)

criterion = nn.CrossEntropyLoss()

optimizer = optim.Adam(
    model.parameters(),
    lr=0.001
)

# ==========================
# TRAINING
# ==========================

epochs = 5

for epoch in range(epochs):

    model.train()

    running_loss = 0

    for images, labels in train_loader:

        images = images.to(device)

        labels = labels.to(device)

        optimizer.zero_grad()

        outputs = model(images)

        loss = criterion(
            outputs,
            labels
        )

        loss.backward()

        optimizer.step()

        running_loss += loss.item()

    print(
        f"Epoch {epoch+1}, Loss: {running_loss}"
    )

# ==========================
# SAVE MODEL
# ==========================

torch.save(
    model.state_dict(),
    "../models/lung_model.pth"
)

print("Lung model saved")