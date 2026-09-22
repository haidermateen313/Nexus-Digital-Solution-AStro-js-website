import os
import shutil
import re
import glob

artifacts_dir = r"C:\Users\haide\.gemini\antigravity-ide\brain\6b62d179-5533-455d-a2c2-215ca710f831"
public_images_dir = r"f:\project astra\astro_app\public\images"
pages_dir = r"f:\project astra\astro_app\src\pages"

# Mapping of page name to image prefix
page_to_img_prefix = {
    'about': 'about_3d_hero',
    'work': 'work_3d_hero',
    'service': 'service_3d_hero',
    'solutions': 'solutions_3d_hero',
    'contacts': 'contact_3d_hero'
}

for page, prefix in page_to_img_prefix.items():
    # Find the generated image in artifacts
    search_pattern = os.path.join(artifacts_dir, f"{prefix}_*.jpg")
    matches = glob.glob(search_pattern)
    if not matches:
        print(f"Could not find image for {prefix}")
        continue
    
    src_img = matches[0]
    dest_filename = f"{prefix}.jpg"
    dest_img = os.path.join(public_images_dir, dest_filename)
    
    # Copy image
    shutil.copy2(src_img, dest_img)
    print(f"Copied {dest_filename}")
    
    # Update the corresponding .astro file
    astro_file = os.path.join(pages_dir, f"{page}.astro")
    if os.path.exists(astro_file):
        with open(astro_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace the first image src
        def replace_src(match):
            return re.sub(r'src="[^"]+"', f'src="/images/{dest_filename}"', match.group(0))
        
        new_content = re.sub(r'<img[^>]+>', replace_src, content, count=1)
        
        if new_content != content:
            with open(astro_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated {page}.astro")

print("All specific 3D images applied successfully!")
