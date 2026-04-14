import re

def clean_text(text):
    """
    Clean OCR extracted text (advanced version)
    """

    # 1️⃣ Remove new lines
    text = text.replace('\n', ' ')

    # 2️⃣ Remove extra spaces
    text = " ".join(text.split())

    # 3️⃣ Remove unwanted symbols (basic cleaning)
    text = re.sub(r'[^A-Za-z0-9.,!?\'"()\- ]+', '', text)

    # 4️⃣ Fix common OCR mistakes (optional smart correction)
    text = text.replace('0', 'O')   # 0 → O
    text = text.replace('1', 'I')   # 1 → I

    # 5️⃣ Final strip
    return text.strip()