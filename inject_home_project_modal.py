import re

work_file = r"f:\project astra\astro_app\src\pages\work.astro"
index_file = r"f:\project astra\astro_app\src\pages\index.astro"

with open(work_file, 'r', encoding='utf-8') as f:
    work_content = f.read()

# 1. Extract Modal HTML
modal_html_match = re.search(r'<!-- BEGIN: CaseStudyModal -->[\s\S]*?<!-- END: CaseStudyModal -->', work_content)
modal_script_match = re.search(r'<!-- BEGIN: CaseStudyModalScript -->[\s\S]*?<!-- END: CaseStudyModalScript -->', work_content)

if not modal_html_match or not modal_script_match:
    print("Could not find modal HTML or Script in work.astro")
    exit(1)

modal_code = modal_html_match.group(0) + '\n' + modal_script_match.group(0)

with open(index_file, 'r', encoding='utf-8') as f:
    index_content = f.read()

# 2. Append to index.astro if not already there
if '<!-- BEGIN: CaseStudyModal -->' not in index_content:
    index_content = index_content.replace('</body>', f'\n{modal_code}\n</body>')
    print("Injected Modal HTML and Script into index.astro")
else:
    print("Modal HTML already exists in index.astro")

# 3. Add data-project-id to the 4 project cards in index.astro
# Card 1: websites -> nextgen-solutions
# Card 2: apps -> fittrack
# Card 3: ai -> smartsupport-ai
# Card 4: marketing -> localbizz

mappings = [
    ('data-category="websites"', 'data-category="websites" data-project-id="nextgen-solutions"'),
    ('data-category="apps"', 'data-category="apps" data-project-id="fittrack"'),
    ('data-category="ai"', 'data-category="ai" data-project-id="smartsupport-ai"'),
    ('data-category="marketing"', 'data-category="marketing" data-project-id="localbizz"')
]

for old_str, new_str in mappings:
    # Ensure we only replace if not already present
    if new_str not in index_content:
        index_content = index_content.replace(old_str, new_str)
        print(f"Injected {new_str}")

with open(index_file, 'w', encoding='utf-8') as f:
    f.write(index_content)

print("Done updating index.astro!")
