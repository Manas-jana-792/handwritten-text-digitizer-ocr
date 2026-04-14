import streamlit as st
import cv2
import numpy as np
from PIL import Image
from src.preprocessing import preprocess_image
from src.ocr_engine import extract_text
from src.postprocessing import clean_text


st.title("🧠 Handwritten Text Digitizer (OCR)")
st.write("Upload an image and extract handwritten text")

# 📤 Upload image
uploaded_file = st.file_uploader("Upload Image", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    # Convert uploaded file to image
    image = Image.open(uploaded_file)

    # Show original image
    st.image(image, caption="📷 Uploaded Image", width="stretch")

    # 🔥 FIX: Convert PIL → OpenCV (RGB → BGR)
    img = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

    # 🔥 Step 1: Preprocess
    processed_img = preprocess_image(img)

    # Show processed image
    st.image(processed_img, caption="⚙️ Processed Image", width="stretch")

    # 🔥 Step 2: OCR
    text = extract_text(processed_img)

    # 🔥 Step 3: Clean text
    cleaned_text = clean_text(text)

    # 🎯 Output
    st.subheader("📄 Extracted Text")
    st.success(cleaned_text)  # better UI 🔥