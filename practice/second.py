
import os
from PIL import Image
import imagehash

# ตั้งค่าพาธไปยังโฟลเดอร์รูปภาพ
image_folder = "switch"
hashes = {}
duplicates = []

# วนลูปดูภาพทุกไฟล์ในโฟลเดอร์
for filename in os.listdir(image_folder):
    file_path = os.path.join(image_folder, filename)

    try:
        with Image.open(file_path) as img:
            img_hash = imagehash.average_hash(img)

            # ถ้า hash ซ้ำ → ถือว่าเป็นภาพซ้ำ
            if img_hash in hashes:
                duplicates.append(file_path)
            else:
                hashes[img_hash] = file_path

    except Exception as e:
        print(f"❌ Error processing {file_path}: {e}")

# ลบภาพที่ซ้ำกัน
for dup_path in duplicates:
    try:
        os.remove(dup_path)
        print(f"🗑️ Deleted duplicate: {dup_path}")
    except Exception as e:
        print(f"❌ Failed to delete {dup_path}: {e}")

print(f"\n✅ Done! Removed {len(duplicates)} duplicate image(s).")
