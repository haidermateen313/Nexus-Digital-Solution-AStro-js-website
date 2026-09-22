import os
import re

dir_path = r"f:\project astra\astro_app\src"

for root, _, files in os.walk(dir_path):
    for filename in files:
        if filename.endswith(".astro"):
            filepath = os.path.join(root, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Revert Image back to img
            content = re.sub(r'<Image\s+inferSize=\{true\}', '<img', content)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

print("Reverted Image component back to standard img tag to fix network fetch issues.")
