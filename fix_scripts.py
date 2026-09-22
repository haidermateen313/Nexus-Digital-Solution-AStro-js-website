import os
import re

dir_path = r"f:\project astra\astro_app\src"

for root, _, files in os.walk(dir_path):
    for filename in files:
        if filename.endswith(".astro"):
            filepath = os.path.join(root, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Add is:inline to all <script> tags so Astro doesn't bundle them and break Tailwind CDN
            content = re.sub(r'<script(?!\s+is:inline)', '<script is:inline', content, flags=re.IGNORECASE)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

print("Added is:inline to all script tags.")
