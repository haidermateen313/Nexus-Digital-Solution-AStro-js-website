import os
import glob
from PIL import Image
import re

base_dir = r"f:\project astra\astro_app"
images_dir = os.path.join(base_dir, "public", "images")
pages_dir = os.path.join(base_dir, "src", "pages")
comp_dir = os.path.join(base_dir, "src", "components")

# 1. Convert and compress images to WebP
print("Optimizing images...")
for filepath in glob.glob(os.path.join(images_dir, "*.*")):
    if filepath.lower().endswith(('.png', '.jpg', '.jpeg')):
        try:
            with Image.open(filepath) as img:
                # Convert to RGB if it's RGBA but we're saving to WebP
                if img.mode in ("RGBA", "P"):
                    img = img.convert("RGBA")
                
                # Resize if extremely large
                max_width = 1200
                if img.width > max_width:
                    ratio = max_width / img.width
                    new_size = (max_width, int(img.height * ratio))
                    img = img.resize(new_size, Image.Resampling.LANCZOS)
                
                new_filepath = os.path.splitext(filepath)[0] + ".webp"
                # Save as webp
                img.save(new_filepath, "WEBP", quality=80)
            
            # Remove original file to save space and enforce webp usage
            os.remove(filepath)
            print(f"Converted {os.path.basename(filepath)} to WebP")
        except Exception as e:
            print(f"Failed to convert {filepath}: {e}")

# 2. Update .astro files and inject lazy loading
print("\nUpdating Astro files...")
def process_astro_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Replace .png and .jpg with .webp
    content = re.sub(r'\.png"', '.webp"', content)
    content = re.sub(r'\.jpg"', '.webp"', content)
    content = re.sub(r'\.jpeg"', '.webp"', content)
    
    # Add lazy loading to all images, but make the first one eager
    # Strategy: find all <img> tags, replace them one by one
    img_pattern = re.compile(r'<img\s+[^>]+>')
    matches = list(img_pattern.finditer(content))
    
    if matches:
        offset = 0
        for i, match in enumerate(matches):
            img_tag = match.group(0)
            # Remove existing loading/decoding attrs to avoid duplicates
            clean_tag = re.sub(r'\s+loading="[^"]+"', '', img_tag)
            clean_tag = re.sub(r'\s+decoding="[^"]+"', '', clean_tag)
            
            if i == 0: # First image (Hero)
                new_tag = clean_tag.replace('<img ', '<img loading="eager" decoding="sync" fetchpriority="high" ')
            else: # All other images
                new_tag = clean_tag.replace('<img ', '<img loading="lazy" decoding="async" ')
            
            # Replace in content (handling offsets since length changes)
            start = match.start() + offset
            end = match.end() + offset
            content = content[:start] + new_tag + content[end:]
            offset += len(new_tag) - len(img_tag)
    
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {os.path.basename(filepath)}")

# Process all astro files
for root, _, files in os.walk(pages_dir):
    for filename in files:
        if filename.endswith(".astro"):
            process_astro_file(os.path.join(root, filename))

for root, _, files in os.walk(comp_dir):
    for filename in files:
        if filename.endswith(".astro"):
            process_astro_file(os.path.join(root, filename))

print("Optimization complete!")
