import os
import re

html_path = r"f:\project astra\service.html"

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Extract header
header_match = re.search(r'(<header.*?</header>)', content, re.DOTALL | re.IGNORECASE)
footer_match = re.search(r'(<footer.*?</footer>)', content, re.DOTALL | re.IGNORECASE)

if not header_match or not footer_match:
    print("Header or footer not found in service.html!")
    exit(1)

header_content = header_match.group(1)
footer_content = footer_match.group(1)

# Function to replace links
def fix_links(text):
    replacements = {
        'href="#home"': 'href="/"',
        'href="#services"': 'href="/service"',
        'href="#solutions"': 'href="/solutions"',
        'href="#work"': 'href="/work"',
        'href="#about"': 'href="/about"',
        'href="#faq"': 'href="/contacts"',
        'href="#contact"': 'href="/contacts"',
        'href="#"': 'href="/"'
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text

header_content = fix_links(header_content)
footer_content = fix_links(footer_content)

comp_dir = r"f:\project astra\astro_app\src\components"
os.makedirs(comp_dir, exist_ok=True)

# Write to Header.astro and Footer.astro without Astro frontmatter, just raw HTML
with open(os.path.join(comp_dir, "Header.astro"), 'w', encoding='utf-8') as f:
    f.write("---\n---\n" + header_content)

with open(os.path.join(comp_dir, "Footer.astro"), 'w', encoding='utf-8') as f:
    f.write("---\n---\n" + footer_content)

print("Updated Header and Footer using service.html components.")
