import torch
from pytorch_fid import fid_score
import multiprocessing as mp

def main():
    real_path = "gan/real_samples"
    fake_path = "gan/fake_samples"

    device = "cuda" if torch.cuda.is_available() else "cpu"

    fid_value = fid_score.calculate_fid_given_paths(
        [real_path, fake_path],
        batch_size=8,
        device=device,
        dims=2048,
        num_workers=0   # 🔴 CRITICAL FOR WINDOWS
    )

    print("===================================")
    print(f"FID Score (Real vs GAN): {fid_value:.2f}")
    print("===================================")

if __name__ == "__main__":
    mp.freeze_support()
    main()
