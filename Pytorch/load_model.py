
import torch
from torchvision import models

print("Loading pre-trained ResNet-50 model...")

# Load pretrained weights
weights = models.ResNet50_Weights.DEFAULT
model = models.resnet50(weights=weights)

model.eval()

print(f"Model loaded: {model.__class__.__name__}")
print(f"Number of parameters: {sum(p.numel() for p in model.parameters()):,}")

print(f"CUDA available: {torch.cuda.is_available()}")
