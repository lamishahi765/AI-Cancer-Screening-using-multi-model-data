import torch
import torch.nn as nn
import torch.optim as optim

from torchvision.datasets import ImageFolder
from torch.utils.data import DataLoader

from model import CancerCNN
from preprocess import transform

# ======================================
# DATASETS
# ======================================

train_dataset = ImageFolder(
    '../datasets/BrainTumourDataset/Training',
    transform=transform
)

test_dataset = ImageFolder(
    '../datasets/BrainTumourDataset/Testing',
    transform=transform
)

# ======================================
# DATALOADERS
# ======================================

train_loader = DataLoader(
    train_dataset,
    batch_size=16,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=16,
    shuffle=False
)

# ======================================
# DEVICE
# ======================================

device = torch.device(
    'cuda'
    if torch.cuda.is_available()
    else 'cpu'
)

print(f'Using Device: {device}')

# ======================================
# CLASSES
# ======================================

classes = train_dataset.classes

print('Detected Classes:')

print(classes)

# ======================================
# MODEL
# ======================================

num_classes = len(classes)

model = CancerCNN(
    num_classes=num_classes
).to(device)

# ======================================
# LOSS & OPTIMIZER
# ======================================

criterion = nn.CrossEntropyLoss()

optimizer = optim.Adam(
    model.parameters(),
    lr=0.001
)

# ======================================
# TRAINING LOOP
# ======================================

epochs = 5

best_accuracy = 0

for epoch in range(epochs):

    model.train()

    running_loss = 0

    # ===============================
    # TRAIN
    # ===============================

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

    # ===============================
    # EVALUATION
    # ===============================

    model.eval()

    correct = 0

    total = 0

    with torch.no_grad():

        for images, labels in test_loader:

            images = images.to(device)

            labels = labels.to(device)

            outputs = model(images)

            _, predicted = torch.max(
                outputs.data,
                1
            )

            total += labels.size(0)

            correct += (
                predicted == labels
            ).sum().item()

    accuracy = 100 * correct / total

    print(
        f'Epoch [{epoch+1}/{epochs}]'
        f' | Loss: {running_loss:.4f}'
        f' | Accuracy: {accuracy:.2f}%'
    )

    # ===============================
    # SAVE BEST MODEL
    # ===============================

    if accuracy > best_accuracy:

        best_accuracy = accuracy

        torch.save(
            model.state_dict(),
            '../models/best_model.pth'
        )

        print('Best Model Saved')

# ======================================
# FINAL RESULT
# ======================================

print(
    f'Final Best Accuracy: {best_accuracy:.2f}%'
)

print('Training Completed')

