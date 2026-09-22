from rembg import remove, new_session
import os

session = new_session("u2netp")

input_dir = r"f:\project astra\astro_app\public\images"
images = [
    "premium_3d_hero.webp",
    "about_3d_hero.webp",
    "service_3d_hero.webp",
    "solutions_3d_hero.webp",
    "contact_3d_hero.webp",
    "work_3d_hero.webp"
]

for img_name in images:
    input_path = os.path.join(input_dir, img_name)
    output_path = os.path.join(input_dir, img_name.replace(".webp", "_nobg.webp"))
    
    if os.path.exists(input_path):
        print(f"Processing {img_name}...")
        with open(input_path, 'rb') as i:
            with open(output_path, 'wb') as o:
                input_data = i.read()
                output_data = remove(input_data, session=session)
                o.write(output_data)
        print(f"Done processing {img_name}")
    else:
        print(f"File not found: {input_path}")

print("All images processed successfully with u2netp.")
