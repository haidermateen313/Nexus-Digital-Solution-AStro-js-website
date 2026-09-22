import re

filepath = r"f:\project astra\astro_app\src\pages\index.astro"

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Define keys in order of appearance in Our Services section
keys = [
    'web-development',
    'app-development',
    'ai-automation',
    'ai-agent-integration',
    'seo',
    'meta-ads',
    'google-profile',
    'google-ads'
]

# We know the exact string of the div we need to replace
target_div = '<div class="spotlight-card spotlight-card-light card-hover-effect bg-white p-6 rounded-2xl border border-slate-200/80 hover:border-orange-300 shadow-sm flex flex-col justify-between group cursor-pointer transition-all duration-300">'

# Let's count how many we have to ensure it matches
print("Found instances of target div:", content.count(target_div))

# We'll split the content by the target div, and re-join with the unique replacements
parts = content.split(target_div)

if len(parts) == 9: # 8 keys + 1 = 9 parts
    new_content = parts[0]
    for i in range(8):
        # Construct replacement
        replacement_div = f'<div class="spotlight-card spotlight-card-light card-hover-effect bg-white p-6 rounded-2xl border border-slate-200/80 hover:border-orange-300 shadow-sm flex flex-col justify-between group cursor-pointer transition-all duration-300" onclick="openServiceModal(\'{keys[i]}\')">'
        new_content += replacement_div + parts[i+1]
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Successfully updated the 8 service cards with onclick handlers.")
else:
    print(f"Error: Expected 8 instances of the div, but found {len(parts) - 1}.")
