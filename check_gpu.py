import torch
import torch_directml

def check_gpu():
    print(f"PyTorch version: {torch.__version__}")

    # DirectML check
    if torch_directml.is_available():
        device = torch_directml.device()
        print(f"AMD GPU (DirectML) is AVAILABLE.")
        print(f"Using device: {device}")

        # Simple tensor test
        x = torch.tensor([1.0, 2.0, 3.0]).to(device)
        print(f"Tensor on device: {x}")
    else:
        print("AMD GPU (DirectML) is NOT available. Check your installation.")

if __name__ == "__main__":
    check_gpu()
