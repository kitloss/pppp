
import pandas as pd
import requests
import os
from urllib.parse import urljoin

csv_path = "MouserSearchDownload.csv"  # แก้ชื่อไฟล์ตามจริง
image_column = "image"
output_folder = "MouserSearchDownload"

os.makedirs(output_folder, exist_ok=True)
df = pd.read_csv(csv_path)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
}

for idx, img_url in enumerate(df[image_column]):
    if pd.isna(img_url) or not isinstance(img_url, str):
        continue

    full_url = urljoin("https:", img_url.strip())
    try:
        response = requests.get(full_url, headers=headers, timeout=10)
        response.raise_for_status()

        filename = f"image_{idx+1:03}.jpg"
        file_path = os.path.join(output_folder, filename)
        with open(file_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Downloaded: {filename}")

    except Exception as e:
        print(f"❌ Failed to download image at row {idx+1}: {e}")

