import os
import re
import urllib.request
import hashlib
import time
import socket

# Increase timeout
socket.setdefaulttimeout(15)

base_dir = r"f:\project astra\astro_app"
pages_dir = os.path.join(base_dir, "src", "pages")
comp_dir = os.path.join(base_dir, "src", "components")
public_images_dir = os.path.join(base_dir, "public", "images")

os.makedirs(public_images_dir, exist_ok=True)

url_pattern = re.compile(r'src="(https://lh3\.googleusercontent\.com/[^"]+)"')
url_to_local = {}

def process_directory(directory):
    for root, _, files in os.walk(directory):
        for filename in files:
            if filename.endswith(".astro"):
                filepath = os.path.join(root, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                urls = url_pattern.findall(content)
                if not urls:
                    continue
                
                print(f"Found {len(urls)} images in {filename}")
                new_content = content
                for url in set(urls):
                    if url not in url_to_local:
                        url_hash = hashlib.md5(url.encode()).hexdigest()[:8]
                        local_filename = f"img_{url_hash}.png"
                        local_filepath = os.path.join(public_images_dir, local_filename)
                        
                        if not os.path.exists(local_filepath):
                            print(f"Downloading {local_filename}...")
                            success = False
                            for attempt in range(3):
                                try:
                                    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                                    with urllib.request.urlopen(req) as response, open(local_filepath, 'wb') as out_file:
                                        out_file.write(response.read())
                                    success = True
                                    print("Success!")
                                    break
                                except Exception as e:
                                    print(f"Attempt {attempt+1} failed: {e}")
                                    time.sleep(2)
                            
                            if not success:
                                print(f"Failed to download {url}")
                                continue
                        
                        url_to_local[url] = f"/images/{local_filename}"
                    
                    new_content = new_content.replace(url, url_to_local[url])
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)

print("Starting asset download and replacement process...")
process_directory(pages_dir)
process_directory(comp_dir)
print("Process completed!")
