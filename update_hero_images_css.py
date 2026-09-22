import os
import re

astro_dir = r"f:\project astra\astro_app\src\pages"
files = ["index.astro", "about.astro", "service.astro", "solutions.astro", "contacts.astro", "work.astro"]

for file in files:
    filepath = os.path.join(astro_dir, file)
    if not os.path.exists(filepath):
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    original_content = content
    
    # We find all style attributes containing "mix-blend-mode: multiply;" 
    # and ensure they also have "filter: contrast(1.15) brightness(1.05);"
    
    def add_filter(match):
        style_content = match.group(1)
        if 'filter:' not in style_content:
            return f'style="{style_content} filter: contrast(1.15) brightness(1.05);"'
        else:
            # If it already has a filter (like drop-shadow), we inject contrast/brightness into it
            new_style = re.sub(r'filter:\s*([^;"]+)', r'filter: \1 contrast(1.15) brightness(1.05)', style_content)
            return f'style="{new_style}"'

    # Match style="...mix-blend-mode: multiply;..."
    content = re.sub(r'style="([^"]*mix-blend-mode:\s*multiply;[^"]*)"', add_filter, content)
    
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {file}")
    else:
        print(f"No changes in {file}")

print("Done updating CSS.")
