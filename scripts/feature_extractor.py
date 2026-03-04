import cv2
import numpy as np

def compute_brisque_scores(image_path):
    img = cv2.imread(image_path, 0)  # read in grayscale
    img = cv2.GaussianBlur(img, (7,7), 1.166)

    mean = np.mean(img)
    std = np.std(img)
    score = 100 - (mean + std)  # simple BRISQUE approximation
    return score