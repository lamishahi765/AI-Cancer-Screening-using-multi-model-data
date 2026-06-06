import torch.nn as nn
import torchvision.models as models

class LungCancerCNN(nn.Module):

    def __init__(self, num_classes=6):

        super().__init__()

        self.model = models.resnet18(
            pretrained=True
        )

        self.model.fc = nn.Linear(
            self.model.fc.in_features,
            num_classes
        )

    def forward(self, x):

        return self.model(x)