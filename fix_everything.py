import os
import re

astro_dir = r"f:\project astra\astro_app\src\pages"
files = ["index.astro", "about.astro", "service.astro", "solutions.astro", "contacts.astro", "work.astro"]

style_to_inject = 'mix-blend-mode: multiply; filter: contrast(1.15) brightness(1.05); mask-image: radial-gradient(black 65%, transparent 98%);'
style_attr = f'style="{style_to_inject}"'

for file in files:
    filepath = os.path.join(astro_dir, file)
    if not os.path.exists(filepath):
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    original_content = content
    
    # 1. Revert any _nobg.webp to .webp
    content = content.replace("_nobg.webp", ".webp")
    
    # 2. Inject the correct style for any hero image
    # The hero images contain "_3d_hero.webp"
    # We will find the img tag and replace or add the style attribute
    def fix_img_tag(match):
        img_tag = match.group(0)
        # Remove any existing style attribute
        img_tag = re.sub(r'\s*style="[^"]*"', '', img_tag)
        # Add our new style attribute before the closing /> or >
        if img_tag.endswith('/>'):
            img_tag = img_tag[:-2] + f' {style_attr}/>'
        else:
            img_tag = img_tag[:-1] + f' {style_attr}>'
        return img_tag

    # Match <img ... _3d_hero.webp ... >
    content = re.sub(r'<img[^>]*_3d_hero\.webp[^>]*>', fix_img_tag, content)
    
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed {file}")
    else:
        print(f"No changes in {file}")

print("Done fixing images.")
