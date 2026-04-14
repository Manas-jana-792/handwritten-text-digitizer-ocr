from src.preprocessing import preprocess_image
from src.ocr_engine import extract_text
from src.postprocessing import clean_text
import cv2
import os


# ✅ Image path
image_path = "data/iam_samples/my_test.png"


# ✅ Check file exists
if not os.path.exists(image_path):
    print("❌ Image not found:", image_path)
    exit()


# 🔥 Step 0: Read image (IMPORTANT FIX 🔥)
img = cv2.imread(image_path)

if img is None:
    print("❌ Error loading image")
    exit()


# 🔥 Step 1: Preprocess image
processed_img = preprocess_image(img)


# 🔍 DEBUG: Save processed image
cv2.imwrite("outputs/debug_image.png", processed_img)


# 🔥 Step 2: OCR
text = extract_text(processed_img)


# 🔥 Step 3: Post-processing (IMPORTANT)
cleaned_text = clean_text(text)


# 🔥 Step 4: Output print
print("\n📄 Extracted Text:\n", cleaned_text)


# 🔥 Step 5: Save output
with open("outputs/extracted_text.txt", "w") as f:
    f.write(cleaned_text)


# ✅ Final message
print("\n✅ Output saved in outputs/extracted_text.txt")