import os
import re

base_dir = r"f:\project astra\astro_app"
pages_dir = os.path.join(base_dir, "src", "pages")
comp_dir = os.path.join(base_dir, "src", "components")

url_pattern = re.compile(r'/images/placeholder\.jpg[^\"]*')

def replace_in_dir(directory):
    for root, _, files in os.walk(directory):
        for filename in files:
            if filename.endswith(".astro"):
                filepath = os.path.join(root, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                new_content = url_pattern.sub('/images/placeholder.jpg', content)
                
                if new_content != content:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)

replace_in_dir(pages_dir)
replace_in_dir(comp_dir)
print("Malformed placeholder URLs fixed.")
