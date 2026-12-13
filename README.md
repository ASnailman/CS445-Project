# CS445-Project

CS445 Project Code

# Automatic Image Enhancement Using Adaptive Processing

## Overview

The goal of this project is to automatically enhance images based on
their characteristics. Different images can have different problems,
such as poor exposure, low contrast, noise, and color imbalance.
Instead of applying the same processing to every image, we want to
use measurements from the input image to determine which
enhancement methods should be applied.

## Enhancement methods

Currently implemented:

- Gamma correction
- Contrast stretching
- Gaussian denoising
- Image quality analysis

Remaining:

- Histogram equalization
- Color balancing
- Adaptive enhancement
- Comparison of individual methods with adaptive enhancement

Gamma correction and contrast stretching are performed on the Y
channel of the YCrCb color space. Contrast stretching and denoising
also have adjustable strength parameters.

The image analysis functions measure brightness, contrast,
intensity range, noise, color imbalance, and clipping.

## File organization

- enhancement.py: gamma correction, contrast stretching, and denoising
- analysis.py: functions for measuring image characteristics
- test_enhancement.py: tests gamma correction and contrast stretching
- test_analysis.py: tests image analysis and denoising
- requirements.txt: required Python packages
- data/: input images used for testing
- results/: output figures and results

## Setup

Python is required to run the project.

Install the required packages:

    pip install -r requirements.txt

The main packages used are NumPy, OpenCV, and Matplotlib.

## Dataset

We collected seven images with different image quality issues:

- color_imbalanced.jpg
- high_quality_img.jpg
- low_contrast.jpg
- noisy.jpg
- overexposed.jpg
- underexposed.jpg
- underexposed_glare_brownhighlights.jpg

Dataset link: [insert dataset link here]

Download the images and place them in the data folder before
running the test scripts.

## Running the code

Run the following commands from the main project directory.

To test gamma correction and contrast stretching:

    python test_enhancement.py

This uses underexposed.jpg and compares the original image with
gamma correction, contrast stretching, and combined processing.
It also displays the intensity histograms and prints the brightness
and contrast measurements.

To test image analysis and denoising:

    python test_analysis.py

This prints the image quality measurements for each image in the
data folder. It also compares moderate and full Gaussian denoising
on noisy.jpg.

The generated figures are saved in the results folder.

## Preliminary results

Gamma correction improved the brightness of the underexposed
image, while contrast stretching increased its contrast. Combining
the two methods produced a more moderate enhancement than full
contrast stretching.

Gaussian filtering reduced the estimated noise in the noisy image,
although stronger filtering also removed some fine details.

The image analysis measurements generally corresponded with the
different quality issues in our test images.
