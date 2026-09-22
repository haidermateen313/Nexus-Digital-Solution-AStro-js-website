import os
import re

dir_path = r"f:\project astra\astro_app\src\pages"

for filename in os.listdir(dir_path):
    if not filename.endswith(".astro"): continue
    filepath = os.path.join(dir_path, filename)
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        continue
    
    # Avoid duplicate imports
    if "astro:assets" not in content:
        import_stmt = "import { Image } from 'astro:assets';"
        if content.startswith('---'):
            content = re.sub(r'^---\n', f"---\n{import_stmt}\n", content)
        else:
            content = f"---\n{import_stmt}\n---\n" + content
    
    def replace_img(match):
        attrs = match.group(1)
        # Ensure it is self-closing
        if not attrs.strip().endswith('/'):
            attrs += '/'
        return f"<Image inferSize={{true}} {attrs}>"

    # Regex to match <img ... >
    content = re.sub(r'<img\s+([^>]+)>', replace_img, content, flags=re.IGNORECASE)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print("Image tags replaced with Astro Image components.")

# Update astro.config.mjs
config_path = r"f:\project astra\astro_app\astro.config.mjs"
config_content = """import { defineConfig } from 'astro/config';

// https://astro.build/config
export default defineConfig({
  image: {
    remotePatterns: [{ protocol: 'https' }],
  }
});
"""
with open(config_path, 'w', encoding='utf-8') as f:
    f.write(config_content)
print("Astro config updated for remote images.")
