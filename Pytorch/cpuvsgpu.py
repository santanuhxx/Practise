import time
import torch
size = 5000

# CPU computation
t_cpu = torch.rand(size, size)

start = time.time()
result_cpu = torch.matmul(t_cpu, t_cpu)
cpu_time = time.time() - start

# GPU computation
if torch.cuda.is_available():
    t_gpu = torch.rand(size, size, device='cuda')

    _ = torch.matmul(t_gpu, t_gpu)

    torch.cuda.synchronize()

    start = time.time()
    result_gpu = torch.matmul(t_gpu, t_gpu)

    torch.cuda.synchronize()

    gpu_time = time.time() - start

    print(f"GPU time: {gpu_time:.4f} seconds")
    print(f"Speedup: {cpu_time/gpu_time:.2f}x")