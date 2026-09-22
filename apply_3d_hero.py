import os
import shutil
import re

src_img = r"C:\Users\haide\.gemini\antigravity-ide\brain\6b62d179-5533-455d-a2c2-215ca710f831\premium_3d_hero_1790074350429.jpg"
dest_img = r"f:\project astra\astro_app\public\images\premium_3d_hero.jpg"

shutil.copy2(src_img, dest_img)

pages_dir = r"f:\project astra\astro_app\src\pages"

# Update first image in all pages
for root, _, files in os.walk(pages_dir):
    for filename in files:
        if filename.endswith(".astro"):
            filepath = os.path.join(root, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Find the first img tag and replace its src
            # We use a non-greedy match up to the first src="...", then replace it
            def replace_src(match):
                return re.sub(r'src="[^"]+"', 'src="/images/premium_3d_hero.jpg"', match.group(0))
            
            new_content = re.sub(r'<img[^>]+>', replace_src, content, count=1)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)

# Now update the Header.astro to add continuous floating animation
header_path = r"f:\project astra\astro_app\src\components\Header.astro"
with open(header_path, 'r', encoding='utf-8') as f:
    header_content = f.read()

# Replace the single animation with a dual animation (entrance + continuous float)
old_anim = "animation: smoothScaleIn 1.2s cubic-bezier(0.16, 1, 0.3, 1) backwards !important;"
new_anim = """
    animation: smoothScaleIn 1.2s cubic-bezier(0.16, 1, 0.3, 1) backwards !important;
  }
  
  @keyframes floatContinuous {
    0% { transform: translateY(0px) scale(1); }
    50% { transform: translateY(-15px) scale(1.02); }
    100% { transform: translateY(0px) scale(1); }
  }
  
  /* Add continuous float wrapper behavior using a secondary animation */
  section:first-of-type img.w-full {
    animation: smoothScaleIn 1.2s cubic-bezier(0.16, 1, 0.3, 1) backwards, floatContinuous 6s ease-in-out infinite alternate !important;
    animation-delay: 0.35s, 1.5s !important;
"""
if old_anim in header_content:
    header_content = header_content.replace(old_anim, new_anim.strip())
    with open(header_path, 'w', encoding='utf-8') as f:
        f.write(header_content)

print("3D Hero Image and animations applied!")
