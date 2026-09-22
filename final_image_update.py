import os
import re

astro_dir = r"f:\project astra\astro_app\src\pages"
files = ["index.astro", "about.astro", "service.astro", "solutions.astro", "contacts.astro", "work.astro"]

# We only want to target specific files so we don't accidentally replace other webp images
image_mappings = {
    "premium_3d_hero.webp": "premium_3d_hero_nobg.webp",
    "about_3d_hero.webp": "about_3d_hero_nobg.webp",
    "service_3d_hero.webp": "service_3d_hero_nobg.webp",
    "solutions_3d_hero.webp": "solutions_3d_hero_nobg.webp",
    "contact_3d_hero.webp": "contact_3d_hero_nobg.webp",
    "work_3d_hero.webp": "work_3d_hero_nobg.webp"
}

for file in files:
    filepath = os.path.join(astro_dir, file)
    if not os.path.exists(filepath):
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    original_content = content
    
    # 1. Update image paths
    for old_img, new_img in image_mappings.items():
        content = content.replace(f"/{old_img}", f"/{new_img}")
    
    # 2. Find the img tags for these hero images and strip their inline style completely
    def strip_style(match):
        img_tag = match.group(0)
        # Remove any style attribute
        img_tag = re.sub(r'\s*style="[^"]*"', '', img_tag)
        return img_tag

    # Match <img ... _3d_hero_nobg.webp ... >
    content = re.sub(r'<img[^>]*_3d_hero_nobg\.webp[^>]*>', strip_style, content)
    
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {file}")
    else:
        print(f"No changes in {file}")

print("Done finalizing image paths and stripping blend-mode styles.")
