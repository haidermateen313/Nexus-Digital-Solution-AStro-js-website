import os

filepath = r"f:\project astra\astro_app\src\components\Header.astro"
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Append the global blend CSS
global_blend_css = """
  /* Global Image Blending for all sections */
  body img:not(.w-16):not(.w-20):not(.w-14) {
    mix-blend-mode: multiply;
    -webkit-mask-image: radial-gradient(ellipse at center, rgba(0,0,0,1) 65%, rgba(0,0,0,0) 98%);
    mask-image: radial-gradient(ellipse at center, rgba(0,0,0,1) 65%, rgba(0,0,0,0) 98%);
    border: none !important;
  }
"""

# Insert before the closing </style> tag if it exists
if "</style>" in content:
    content = content.replace("</style>", global_blend_css + "\n</style>")
else:
    content += f"\n<style is:global>\n{global_blend_css}\n</style>"

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Global image blending CSS injected.")
