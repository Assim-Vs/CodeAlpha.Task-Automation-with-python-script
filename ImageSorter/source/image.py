from PIL import Image
import os

# Path to your source folder
source_folder = r"C:\Users\ASSIM\Desktop\Python Development\Task Automation\ImageSorter\source"

# Create 3 simple .jpg files
for i in range(1, 4):
    img = Image.new("RGB", (200, 200), color=(i * 40, i * 60, i * 80))
    file_path = os.path.join(source_folder, f"sample_{i}.jpg")
    img.save(file_path)
    print(f"Created: {file_path}")

print("✅ 3 sample .jpg files created successfully!")
