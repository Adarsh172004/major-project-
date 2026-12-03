"""Quick test: verify the new 40-feature image pipeline works end-to-end."""
import sys, os
sys.path.insert(0, '.')
from utils import extract_image_features, process_image

dep_dir = 'dataset_images/depressed'
nrm_dir = 'dataset_images/normal'

print("=== DEPRESSED images ===")
for f in sorted(os.listdir(dep_dir))[:4]:
    p = os.path.join(dep_dir, f)
    score = process_image(p)
    label = 'Depressed' if score and score > 0.5 else 'Not Depressed'
    print(f"  [{label} | {(score or 0)*100:.1f}%] {f}")

print()
print("=== NORMAL images ===")
for f in sorted(os.listdir(nrm_dir))[:4]:
    p = os.path.join(nrm_dir, f)
    score = process_image(p)
    label = 'Depressed' if score and score > 0.5 else 'Not Depressed'
    print(f"  [{label} | {(score or 0)*100:.1f}%] {f}")
