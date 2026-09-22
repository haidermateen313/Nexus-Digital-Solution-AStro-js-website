import re
import glob

for filepath in glob.glob(r'f:\project astra\astro_app\src\pages\*.astro'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove Tailwind CDN globally for performance
    content = re.sub(r'<script is:inline src="https://cdn\.tailwindcss\.com\?plugins=forms,container-queries"></script>\n?', '', content)
    
    # For solutions.astro specifically, remove opacity-0 and animate classes that rely on CDN inline config
    if 'solutions.astro' in filepath:
        content = re.sub(r'<script is:inline>\s*tailwind\.config\s*=\s*\{.*?\}\s*<\/script>\n?', '', content, flags=re.DOTALL)
        content = re.sub(r'\s*opacity-0', '', content)
        content = re.sub(r'\s*animate-fade-in-up', '', content)
        content = re.sub(r'\s*animate-fade-in', '', content)
        content = re.sub(r'\s*delay-\d+', '', content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print("Fixed solutions.astro visibility and removed Tailwind CDNs.")
