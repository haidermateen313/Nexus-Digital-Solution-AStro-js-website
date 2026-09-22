import os

def replace_links(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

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
        content = content.replace(old, new)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

header = r"f:\project astra\astro_app\src\components\Header.astro"
footer = r"f:\project astra\astro_app\src\components\Footer.astro"

replace_links(header)
replace_links(footer)

print("Links updated in Header and Footer.")
