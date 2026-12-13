import torch 
print(torch.cuda.memory_allocated() / 1024**3)

print(torch.cuda.memory_reserved() / 1024**3)