# main.py

import os
from Text_to_Speech import (docx_to_audio)

# Define paths
doc_path = r"D:\OneDrive - Wealth Managers (India) Pvt Ltd\Weekly Investment review\Weekly Review 20240324.docx"
output_path = r"D:\OneDrive - Wealth Managers (India) Pvt Ltd\Weekly Investment review\weekly_investment_review_audio.wav"

# Check and run
if os.path.exists(doc_path):
    docx_to_audio(doc_path, output_path)
else:
    print(f"[Error] File not found: {doc_path}")
