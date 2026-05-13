import cv2
import numpy as np


#Blur Filter
def blur(image, ksize=5):

    if image is None:
        return None

    # GaussianBlur requires odd numbers
    if ksize % 2 == 0:
        ksize += 1

    return cv2.GaussianBlur(image, (ksize, ksize), 0)


#Brightness Filter
def brightness(image, value=0):

    if image is None:
        return None

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    h, s, v = cv2.split(hsv)

    # Convert to int16 to avoid overflow
    v = v.astype(np.int16)

    # Add brightness value
    v = v + value

    # Keep within valid range
    v = np.clip(v, 0, 255)

    # Convert back to uint8
    v = v.astype(np.uint8)

    final_hsv = cv2.merge((h, s, v))

    return cv2.cvtColor(final_hsv, cv2.COLOR_HSV2BGR)


#Contrast Filter
def contrast(image, alpha=1.5):

    if image is None:
        return None

    return cv2.convertScaleAbs(image, alpha=alpha, beta=0)


#Sharpness Filter
def sharpness(image, strength=1):

    if image is None:
        return None

    kernel = np.array([
        [0, -1, 0],
        [-1, 5 + strength, -1],
        [0, -1, 0]
    ])

    return cv2.filter2D(image, -1, kernel)


#Grayscale Filter
def grayscale(image):

    if image is None:
        return None

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)


 #Edge Detection
def edge_detect(image, t1=100, t2=200):

    if image is None:
        return None

    edge = cv2.Canny(image, t1, t2)

    return cv2.cvtColor(edge, cv2.COLOR_GRAY2BGR)
