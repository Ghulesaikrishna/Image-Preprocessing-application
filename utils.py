# utils.py

from PIL import Image
import numpy as np
import cv2


# Read uploaded image
def read_image(uploaded_file):

    image = Image.open(uploaded_file)

    return cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)


# Convert OpenCV -> PIL
def cv2_to_pil(image):

    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    return Image.fromarray(rgb)


# Convert PIL -> OpenCV
def pil_to_cv2(image):

    return cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)


# Convert image to bytes
def tobytes(img):

    _, buffer = cv2.imencode(".png", img)

    return buffer.tobytes()
