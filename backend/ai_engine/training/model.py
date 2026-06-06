import torch.nn as nn
import torchvision.models as models

class CancerCNN(nn.Module):

    def __init__(self, num_classes):

        super(CancerCNN, self).__init__()

        self.model = models.resnet18(
            weights=models.ResNet18_Weights.DEFAULT
        )

        self.model.fc = nn.Linear(
            self.model.fc.in_features,
            num_classes
        )

    def forward(self, x):

        return self.model(x)