import cv2
import numpy as np
import matplotlib.pyplot as plt
from enhancement import gamma_correction, contrast_stretch

img = cv2.imread("data/test.jpg")
if img is None:
    raise ValueError("could not load data/test.jpg")

gamma_img = gamma_correction(img, 0.6)
contrast_img = contrast_stretch(img)
combined_img = contrast_stretch(gamma_img, strength=0.5)
images = [img, gamma_img, contrast_img, combined_img]
titles = [
    "original",
    "gamma correction",
    "contrast stretching",
    "combined"
]
plt.figure(figsize=(12, 8))

for i in range(len(images)):
    rgb = cv2.cvtColor(images[i], cv2.COLOR_BGR2RGB)
    gray = cv2.cvtColor(images[i], cv2.COLOR_BGR2GRAY)

    plt.subplot(2, 4, i + 1)
    plt.imshow(rgb)
    plt.title(titles[i])
    plt.axis("off")

    plt.subplot(2, 4, i + 5)
    plt.hist(gray.ravel(), bins=256, range=(0, 256))
    plt.xlim(0, 255)
    plt.xlabel("intensity")

    print(titles[i])
    print("brightness:", round(np.mean(gray), 2))
    print("contrast:", round(np.std(gray), 2))
    print()

plt.tight_layout()
plt.savefig("results/test_enhancement.png", dpi=150)
plt.show()