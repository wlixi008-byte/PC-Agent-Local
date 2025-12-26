"""
Script to download images for the Art History PPT.
It scrapes Wikimedia Commons/Wikipedia pages to find the actual image URLs and downloads them.
"""

import os
import requests
import re

IMAGES_DIR = "images"
if not os.path.exists(IMAGES_DIR):
    os.makedirs(IMAGES_DIR)

TARGETS = [
    {
        "name": "terracotta.jpg",
        "page_url": "https://commons.wikimedia.org/wiki/File:The_Terracotta_Warriors.JPG",
        "fallback_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c9/The_Terracotta_Warriors.JPG/800px-The_Terracotta_Warriors.JPG"
    },
    {
        "name": "fuchun.jpg",
        "page_url": "https://commons.wikimedia.org/wiki/File:Dwelling_in_the_Fuchun_Mountains_(first_half).JPG",
        "fallback_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8b/Dwelling_in_the_Fuchun_Mountains_%28first_half%29.JPG/1280px-Dwelling_in_the_Fuchun_Mountains_%28first_half%29.JPG"
    },
    {
        "name": "xu_beihong_horse.jpg",
        "page_url": "https://commons.wikimedia.org/wiki/File:Xu_Beihong_-_Horse_-_Google_Art_Project.jpg",
        "fallback_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/62/Xu_Beihong_-_Horse_-_Google_Art_Project.jpg/464px-Xu_Beihong_-_Horse_-_Google_Art_Project.jpg"
    }
]

def get_image_url_from_page(page_url):
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        response = requests.get(page_url, headers=headers, timeout=10)
        if response.status_code != 200:
            return None
        
        # Simple regex to find the 'original' or 'large' image url in Wikimedia Commons
        # Look for: "fullMedia"><a href="//upload.wikimedia.org/..."
        match = re.search(r'"fullMedia"><a href="(//upload\.wikimedia\.org/[^"]+)"', response.text)
        if match:
            return "https:" + match.group(1)
        
        # Alternative: Look for standard image display
        match = re.search(r'src="(https://upload\.wikimedia\.org/wikipedia/commons/thumb/[^"]+/\d+px-[^"]+)"', response.text)
        if match:
            return match.group(1)
            
        return None
    except Exception as e:
        print(f"Error scraping {page_url}: {e}")
        return None

def download_image(url, filename):
    try:
        print(f"Downloading {url}...")
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, stream=True, timeout=15)
        if response.status_code == 200:
            with open(filename, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
            print(f"Saved to {filename}")
            return True
        else:
            print(f"Failed to download. Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"Error downloading: {e}")
        return False

def main():
    for target in TARGETS:
        save_path = os.path.join(IMAGES_DIR, target["name"])
        if os.path.exists(save_path):
            print(f"Image {save_path} already exists. Skipping.")
            continue
            
        # Try to get URL from page
        img_url = get_image_url_from_page(target["page_url"])
        
        # If scraping failed, try fallback
        if not img_url:
            print(f"Could not scrape URL for {target['name']}, trying fallback...")
            img_url = target["fallback_url"]
            
        # Download
        success = download_image(img_url, save_path)
        if not success:
            print(f"Could not download image for {target['name']}")

if __name__ == "__main__":
    main()
