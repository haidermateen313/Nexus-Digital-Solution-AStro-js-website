import os
import subprocess

image_dir = r"f:\project astra\astro_app\public\images"
images = [
    "premium_3d_hero.webp",
    "work_3d_hero.webp",
    "solutions_3d_hero.webp",
    "service_3d_hero.webp",
    "contact_3d_hero.webp",
    "about_3d_hero.webp"
]

for img in images:
    input_path = os.path.join(image_dir, img)
    output_path = os.path.join(image_dir, img.replace(".webp", "_nobg.webp"))
    
    if os.path.exists(input_path):
        print(f"Processing {img}...")
        cmd = f'rembg i "{input_path}" "{output_path}"'
        print(f"Running: {cmd}")
        subprocess.run(cmd, shell=True)
        print(f"Done processing {img}\n")
    else:
        print(f"Skipping {img} - file not found.")

print("All images processed successfully.")
