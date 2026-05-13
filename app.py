# app.py

import streamlit as st
from PIL import Image
import cv2
import filters
import utils


# Page Config
st.set_page_config(
    page_title="Image Editor",
    page_icon="🖼️"
)

st.title("🖼️ Image Editing App")


# =========================
# Sidebar Controls
# =========================

st.sidebar.header("Filters")


# Blur Slider
blur = st.sidebar.slider(
    "Blur",
    1,
    51,
    1,
    step=2
)


# Sharpness Slider
sharpness = st.sidebar.slider(
    "Sharpness",
    0.0,
    3.0,
    0.0
)


# Brightness Slider
brightness = st.sidebar.slider(
    "Brightness",
    -100,
    100,
    0
)


# Contrast Slider
contrast = st.sidebar.slider(
    "Contrast",
    0.5,
    3.0,
    1.0
)


# Edge Detection Checkbox
edge = st.sidebar.checkbox("Edge Detection")


# Grayscale Checkbox
gray = st.sidebar.checkbox("Grayscale")


# Edge Thresholds
t1 = st.sidebar.slider(
    "Edge Threshold 1",
    0,
    255,
    100
)

t2 = st.sidebar.slider(
    "Edge Threshold 2",
    0,
    255,
    200
)


# Reset Button
if st.sidebar.button("Reset"):
    st.rerun()


# =========================
# Upload Image
# =========================

file = st.file_uploader(
    "Upload Image",
    type=["jpg", "jpeg", "png"]
)


if file is not None:

    # Open Image
    image = Image.open(file)

    # Convert PIL -> OpenCV
    img = utils.pil_to_cv2(image)

    # Copy Image
    processed = img.copy()


    # =========================
    # Apply Filters
    # =========================

    # Blur
    if blur > 1:
        processed = filters.blur(processed, blur)


    # Sharpness
    if sharpness > 0:
        processed = filters.sharpness(processed, sharpness)


    # Brightness
    if brightness != 0:
        processed = filters.brightness(processed, brightness)
    # Contrast
    if contrast != 1.0:
        processed = filters.contrast(processed, contrast)


    # Grayscale
    if gray:
        processed = filters.grayscale(processed)


    # Edge Detection
    if edge:
        processed = filters.edge_detect(processed, t1, t2)


    # =========================
    # Convert for Display
    # =========================

    # If grayscale/edge image
    if len(processed.shape) == 2:

        display_img = processed

    else:

        display_img = cv2.cvtColor(
            processed,
            cv2.COLOR_BGR2RGB
        )


    # =========================
    # Display Images
    # =========================

    col1, col2 = st.columns(2)

    with col1:

        st.image(
            image,
            caption="Original Image",
            use_container_width=True
        )

    with col2:

        st.image(
            display_img,
            caption="Processed Image",
            use_container_width=True
        )


    # =========================
    # Download Button
    # =========================

    img_bytes = utils.tobytes(processed)

    st.download_button(
        label="Download Image",
        data=img_bytes,
        file_name="edited.png",
        mime="image/png"
    )