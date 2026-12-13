import cv2
import numpy as np

def gamma_correction(img, gamma=0.6):
    if gamma <= 0:
        raise ValueError("gamma must be positive")
    if gamma == 1:
        return img.copy()

    ycc = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
    y = ycc[:, :, 0].astype(np.float32) / 255.0
    y = 255 * y ** gamma
    ycc[:, :, 0] = np.round(y).astype(np.uint8)
    return cv2.cvtColor(ycc, cv2.COLOR_YCrCb2BGR)

def contrast_stretch(img, low=2, high=98, strength=1.0):
    ycc = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
    y = ycc[:, :, 0].astype(np.float32)
    lo, hi = np.percentile(y, [low, high])
    if hi <= lo or strength == 0:
        return img.copy()

    stretched = (y - lo) * 255 / (hi - lo)
    stretched = np.clip(stretched, 0, 255)
    y = (1 - strength) * y + strength * stretched
    ycc[:, :, 0] = np.round(y).astype(np.uint8)
    return cv2.cvtColor(ycc, cv2.COLOR_YCrCb2BGR)

def denoise(img, strength=1.0):
    if strength == 0:
        return img.copy()

    blurred = cv2.GaussianBlur(img, (5, 5), 1.0)
    return cv2.addWeighted(
        img, 1 - strength, blurred, strength, 0
    )
