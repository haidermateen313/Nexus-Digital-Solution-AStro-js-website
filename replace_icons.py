import re

filepath = r"f:\project astra\astro_app\src\pages\index.astro"

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Dictionary mapping exact heading text to the replacement SVG
replacements = {
    'Web Development': '<svg class="w-16 h-16 sm:w-20 sm:h-20 text-brand-orange drop-shadow-md group-hover:scale-105 group-hover:-rotate-3 transition-transform duration-300" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>',
    
    'App Development': '<svg class="w-16 h-16 sm:w-20 sm:h-20 text-brand-orange drop-shadow-md group-hover:scale-105 group-hover:rotate-3 transition-transform duration-300" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M10.5 1.5H8.25A2.25 2.25 0 006 3.75v16.5a2.25 2.25 0 002.25 2.25h7.5A2.25 2.25 0 0018 20.25V3.75a2.25 2.25 0 00-2.25-2.25H13.5m-3 0V3h3V1.5m-3 0h3m-3 18.75h3"></path></svg>',
    
    'AI Automation': '<svg class="w-16 h-16 rounded-2xl text-brand-orange drop-shadow-md transition-transform duration-300 group-hover:scale-105 group-hover:rotate-3" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M3.75 13.5l10.5-11.25L12 10.5h8.25L9.75 21.75 12 13.5H3.75z" /></svg>',
    
    'AI Agent Integration': '<svg class="w-16 h-16 rounded-2xl text-brand-orange drop-shadow-md transition-transform duration-300 group-hover:scale-105 group-hover:-rotate-3" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M14.25 9.75L16.5 12l-2.25 2.25m-4.5 0L7.5 12l2.25-2.25M6 20.25h12A2.25 2.25 0 0020.25 18V6A2.25 2.25 0 0018 3.75H6A2.25 2.25 0 003.75 6v12A2.25 2.25 0 006 20.25z" /></svg>',
    
    'AI Integration': '<svg class="w-16 h-16 rounded-2xl text-brand-orange drop-shadow-md transition-transform duration-300 group-hover:scale-105 group-hover:rotate-3" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M13.19 8.688a4.5 4.5 0 011.242 7.244l-4.5 4.5a4.5 4.5 0 01-6.364-6.364l1.757-1.757m13.35-.622l1.757-1.757a4.5 4.5 0 00-6.364-6.364l-4.5 4.5a4.5 4.5 0 001.242 7.244" /></svg>',
    
    'SEO • GEO • AEO': '<svg class="w-14 h-14 text-brand-orange drop-shadow-md group-hover:scale-105 group-hover:rotate-3 transition-transform duration-300" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-5.197-5.197m0 0A7.5 7.5 0 105.196 5.196a7.5 7.5 0 0010.607 10.607zM10.5 7.5v6m3-3h-6" /></svg>',
    
    'Google Ads': '<svg class="w-14 h-14 text-brand-orange drop-shadow-md group-hover:scale-105 group-hover:-rotate-3 transition-transform duration-300" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6v12m-3-2.818l.879.659c1.171.879 3.07.879 4.242 0 1.172-.879 1.172-2.303 0-3.182C13.536 12.219 12.768 12 12 12c-.725 0-1.45-.22-2.003-.659-1.106-.879-1.106-2.303 0-3.182s2.9-.879 4.006 0l.415.33M21 12a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>',
    
    'Meta Ads': '<svg class="w-14 h-14 text-brand-orange drop-shadow-md group-hover:scale-105 group-hover:rotate-3 transition-transform duration-300" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M18 18.72a9.094 9.094 0 003.741-.479 3 3 0 00-4.682-2.72m.94 3.198l.001.031c0 .225-.012.447-.037.666A11.944 11.944 0 0112 21c-2.17 0-4.207-.576-5.963-1.584A6.062 6.062 0 016 18.719m12 0a5.971 5.971 0 00-.941-3.197m0 0A5.995 5.995 0 0012 12.75a5.995 5.995 0 00-5.058 2.772m0 0a3 3 0 00-4.681 2.72 8.986 8.986 0 003.74.477m.94-3.197a5.971 5.971 0 00-.94 3.197M15 6.75a3 3 0 11-6 0 3 3 0 016 0zm6 3a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 0zm-13.5 0a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 0z" /></svg>',
    
    'TikTok Ads': '<svg class="w-14 h-14 text-brand-orange drop-shadow-md group-hover:scale-105 group-hover:rotate-3 transition-transform duration-300" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5.25 5.653c0-.856.917-1.398 1.667-.986l11.54 6.348a1.125 1.125 0 010 1.971l-11.54 6.347a1.125 1.125 0 01-1.667-.985V5.653z" /></svg>',
    
    'Google Profile': '<svg class="w-14 h-14 text-brand-orange drop-shadow-md group-hover:scale-105 group-hover:-rotate-3 transition-transform duration-300" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 10.5a3 3 0 11-6 0 3 3 0 016 0z" /><path stroke-linecap="round" stroke-linejoin="round" d="M19.5 10.5c0 7.142-7.5 11.25-7.5 11.25S4.5 17.642 4.5 10.5a7.5 7.5 0 1115 0z" /></svg>'
}

original_content = content

for title, svg in replacements.items():
    # We want to match:
    # <img ... />
    # </div>
    # <h4 ...>Title</h4>
    
    # regex to find the img tag immediately preceding this exact title (within 200 chars)
    pattern = re.compile(r'(<img[^>]+>)\s*</div>\s*<h[34][^>]*>' + re.escape(title) + r'</h[34]>', re.DOTALL)
    
    match = pattern.search(content)
    if match:
        full_match = match.group(0)
        img_tag = match.group(1)
        
        # Replace the img tag with the SVG in the matched substring
        new_substring = full_match.replace(img_tag, svg)
        
        # Update the main content
        content = content.replace(full_match, new_substring)
        print(f"Replaced icon for {title}")
    else:
        print(f"Could not find match for {title}")

if content != original_content:
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("All icons successfully updated!")
else:
    print("No changes made.")
