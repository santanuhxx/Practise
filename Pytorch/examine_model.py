# examine_model.py
import torch

from torchvision import models

model = models.resnet50(
    weights=models.ResNet50_Weights.DEFAULT
)

# Print model summary
print("Model Architecture:")
print(model)

# Count layers by type
layer_counts = {}
for name, module in model.named_modules():
    layer_type = module.__class__.__name__
    layer_counts[layer_type] = layer_counts.get(layer_type, 0) + 1

print("\nLayer Counts:")
for layer_type, count in sorted(layer_counts.items()):
    print(f"  {layer_type}: {count}")

# Model input requirements
print("\nModel Expectations:")
print("  Input shape: [batch_size, 3, 224, 224]")
print("  Input type: float32 tensor")
print("  Output shape: [batch_size, 1000] (ImageNet classes)")

total_params = sum(p.numel() for p in model.parameters())

trainable_params = sum(
    p.numel() for p in model.parameters()
    if p.requires_grad
)

print("Total parameters:", total_params)
print("Trainable parameters:", trainable_params)