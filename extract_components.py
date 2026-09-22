import os
import re

dir_path = r"f:\project astra\astro_app\src\pages"
index_path = os.path.join(dir_path, "index.astro")

with open(index_path, 'r', encoding='utf-8') as f:
    index_content = f.read()

# Extract header
header_match = re.search(r'(<header.*?</header>)', index_content, re.DOTALL | re.IGNORECASE)
footer_match = re.search(r'(<footer.*?</footer>)', index_content, re.DOTALL | re.IGNORECASE)

if not header_match or not footer_match:
    print("Header or footer not found!")
    exit(1)

header_content = header_match.group(1)
footer_content = footer_match.group(1)

comp_dir = r"f:\project astra\astro_app\src\components"
os.makedirs(comp_dir, exist_ok=True)

with open(os.path.join(comp_dir, "Header.astro"), 'w', encoding='utf-8') as f:
    f.write("---\nimport { Image } from 'astro:assets';\n---\n" + header_content)

with open(os.path.join(comp_dir, "Footer.astro"), 'w', encoding='utf-8') as f:
    f.write("---\nimport { Image } from 'astro:assets';\n---\n" + footer_content)

for filename in os.listdir(dir_path):
    if not filename.endswith(".astro"): continue
    filepath = os.path.join(dir_path, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    import_stmt = "import Header from '../components/Header.astro';\nimport Footer from '../components/Footer.astro';"
    if "Header.astro" not in content:
        if content.startswith('---'):
            content = re.sub(r'^---\n', f"---\n{import_stmt}\n", content)
        else:
            content = f"---\n{import_stmt}\n---\n" + content
            
    # Replace header and footer (only first occurrence)
    content = re.sub(r'<header.*?</header>', '<Header />', content, count=1, flags=re.DOTALL | re.IGNORECASE)
    content = re.sub(r'<footer.*?</footer>', '<Footer />', content, count=1, flags=re.DOTALL | re.IGNORECASE)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print("Header and footer extracted and replaced in all files.")
