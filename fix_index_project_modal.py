filepath = r"f:\project astra\astro_app\src\pages\index.astro"

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace .portfolio-card with .portfolio-card, .project-card
old_str = "document.querySelectorAll('.portfolio-card')"
new_str = "document.querySelectorAll('.portfolio-card, .project-card')"

if old_str in content:
    content = content.replace(old_str, new_str)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Replaced querySelectorAll successfully!")
else:
    print(f"Could not find {old_str} in index.astro")
