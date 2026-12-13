import torch

print("Loading pre-trained ResNet-50 model from PyTorch Hub...")
model = torch.hub.load('pytorch/vision:v0.10.0', 'resnet50', pretrained=True)

model.eval()  # Set the model to evaluation mode
print(f"Model loaded: {model.__class__.__name__}")
print(f"Number of parameters: {sum(p.numel() for p in model.parameters())}")