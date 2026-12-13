import os
import cv2
import matplotlib.pyplot as plt
from analysis import analyze_image
from enhancement import denoise

for filename in sorted(os.listdir("data")):
    if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
        continue
    img = cv2.imread(os.path.join("data", filename))

    if img is None:
        continue
    metrics = analyze_image(img)
    print(filename)

    for name, value in metrics.items():
        print(f"  {name}: {value:.4f}")
    print()

img = cv2.imread("data/noisy.jpg")
if img is None:
    raise ValueError("could not load noisy.jpg")
images = [
    img,
    denoise(img, strength=0.5),
    denoise(img, strength=1.0)
]
titles = [
    "original",
    "moderate denoising",
    "full denoising"
]
plt.figure(figsize=(12, 5))

for i in range(len(images)):
    metrics = analyze_image(images[i])
    rgb = cv2.cvtColor(images[i], cv2.COLOR_BGR2RGB)
    plt.subplot(1, 3, i + 1)
    plt.imshow(rgb)
    plt.title(f"{titles[i]}\nnoise: {metrics['noise']:.2f}")
    plt.axis("off")
plt.tight_layout()
plt.savefig("results/test_denoise.png", dpi=150)
plt.show()
