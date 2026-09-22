import os
import re

astro_dir = r"f:\project astra\astro_app\src\pages"
files = ["index.astro", "about.astro", "service.astro", "solutions.astro", "contacts.astro", "work.astro"]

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
    
    # Replace image sources
    for old_img, new_img in image_mappings.items():
        content = content.replace(f"/images/{old_img}", f"/images/{new_img}")
        
    # Remove inline styles that contain mix-blend-mode for these specific hero images
    # We'll target <img> tags that have the new _nobg.webp sources
    for new_img in image_mappings.values():
        pattern = r'(<img[^>]*src="[^"]*' + new_img + r'"[^>]*?)\s*style="[^"]*mix-blend-mode[^"]*"([^>]*>)'
        content = re.sub(pattern, r'\1\2', content)

    # Note: work.astro also had a wrapper div with mix-blend-mode.
    # Let's just remove any style attribute containing mix-blend-mode that is near our images, or just remove all mix-blend-mode styles in hero sections.
    # To be safe and clean, let's just strip all `style="mix-blend-mode: ..."` in the file, since we only used it for these hero images.
    content = re.sub(r'\s*style="[^"]*mix-blend-mode[^"]*"', '', content)
    
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {file}")
    else:
        print(f"No changes in {file}")

print("Done updating astro files.")
