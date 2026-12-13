import cv2
import numpy as np

def estimate_noise(gray):
    gray = gray.astype(np.float32)
    h, w = gray.shape
    gray = gray[:h - h % 2, :w - w % 2]
    if gray.size == 0:
        return 0.0

    residual = (
        gray[0::2, 0::2]
        - gray[0::2, 1::2]
        - gray[1::2, 0::2]
        + gray[1::2, 1::2]
    ) / 2
    mad = np.median(np.abs(residual - np.median(residual)))
    return float(mad / 0.6745)

def analyze_image(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray)
    contrast = np.std(gray)
    low, high = np.percentile(gray, [2, 98])
    channel_means = np.mean(img, axis=(0, 1))
    imbalance = (np.max(channel_means) - np.min(channel_means)) / max(np.mean(channel_means), 1)
    return {
        "brightness": float(brightness),
        "contrast": float(contrast),
        "intensity_range": float(high - low),
        "noise": estimate_noise(gray),
        "color_imbalance": float(imbalance),
        "shadow_clipping": float(np.mean(gray <= 5)),
        "highlight_clipping": float(np.mean(gray >= 250))
    }
