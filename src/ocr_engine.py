import pytesseract
from PIL import Image
import numpy as np
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
def extract_text(image):
    """
    Advanced OCR with best config selection (confidence-based)
    """
    try:
        # Convert OpenCV → PIL
        if not isinstance(image, Image.Image):
            image = Image.fromarray(image)

        configs = [
            '--oem 3 --psm 6',
            '--oem 3 --psm 7',
            '--oem 3 --psm 11'
        ]
        best_text = ""
        best_conf = -1

        for config in configs:
            data = pytesseract.image_to_data(
                image,
                lang='eng',
                config=config,
                output_type=pytesseract.Output.DICT
            )
            words = []
            confs = []
            for i in range(len(data['text'])):
                word = data['text'][i].strip()
                conf = int(data['conf'][i])
                if word != "" and conf > 0:
                    words.append(word)
                    confs.append(conf)
            if len(confs) > 0:
                avg_conf = sum(confs) / len(confs)
                text = " ".join(words)
                # ✅ Best based on confidence
                if avg_conf > best_conf:
                    best_conf = avg_conf
                    best_text = text
        return best_text.strip()

    except Exception as e:
        print("OCR Error:", e)
        return ""