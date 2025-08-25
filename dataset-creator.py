# Install the library to scrape images from the internet (DuckDuckGo Search)
# pip install -q ddgs requests Pillow

# IMPORTANT:
# 1. Run this code in a local environment, as Google Colab may have network restrictions that prevent image downloads.
# 2. After downloading the images, you can perform a manual cleanup to remove irrelevant or low-quality images.

from ddgs import DDGS # Library to search for images on DuckDuckGo
import os
import requests
from PIL import Image
import numpy as np
import shutil

# Step 1: Define a function to download images from DDGS (DuckDuckGo Search)
def download_images(search_term, dest_folder, max_images=200):
    """Downloads images for a given search term and saves them to a destination folder."""
    print(f"Searching for '{search_term}' and downloading to '{dest_folder}'...")
    os.makedirs(dest_folder, exist_ok=True)
    
    with DDGS() as ddgs:
        results_generator = ddgs.images(
            query=search_term,
            max_results=max_images,
            region="wt-wt",
            safesearch="off",
            size=None,
            color=None,
            type_image=None,
            layout=None,
            license_image=None
        )

        image_urls = []
        for i, r in enumerate(results_generator):
            if i >= max_images:
                break
            if r and 'image' in r:
                image_urls.append(r['image'])

    downloaded_count = 0
    for i, url in enumerate(image_urls):
        try:
            response = requests.get(url, stream=True, timeout=5)
            response.raise_for_status()
            
            content_type = response.headers.get('content-type')
            if content_type and 'image' in content_type:
                with Image.open(response.raw) as img:
                    img = img.convert("RGB")
                    img.save(f"{dest_folder}/{downloaded_count+1:03d}.jpg", "JPEG")
                    downloaded_count += 1
            else:
                print(f"Skipping URL (not an image): {url}")

        except Exception as e:
            print(f"Could not download {url}. Error: {e}")

# The rest of the code remains the same...

# Cell 4: Create the directory structure and download the images
BASE_PATH = 'dataset'
TRAIN_PATH = os.path.join(BASE_PATH, 'train')
VALID_PATH = os.path.join(BASE_PATH, 'validation')

CLASSES = ['watch', 'chair', 'cell_phone', 'beer_can'] # Class names (change as needed)
SEARCH_TERMS = { # Search terms for each class (adjust as needed)
    'watch': 'wristwatch product photo',
    'chair': 'chair product photo',
    'cell_phone': 'smartphone product photo',
    'beer_can': 'beer can product photo'
}

for cls_name in CLASSES:
    train_cls_path = os.path.join(TRAIN_PATH, cls_name)
    valid_cls_path = os.path.join(VALID_PATH, cls_name)
    os.makedirs(train_cls_path, exist_ok=True)
    os.makedirs(valid_cls_path, exist_ok=True)
    
    download_images(SEARCH_TERMS[cls_name], train_cls_path)

# Cell 5: Split the data into training and validation sets
VALIDATION_SPLIT = 0.2 # 20% for validation

for cls_name in CLASSES:
    train_cls_path = os.path.join(TRAIN_PATH, cls_name)
    valid_cls_path = os.path.join(VALID_PATH, cls_name)
    
    all_files = os.listdir(train_cls_path)
    np.random.seed(42) 
    np.random.shuffle(all_files)
    
    num_to_move = int(len(all_files) * VALIDATION_SPLIT)
    files_to_move = all_files[:num_to_move]
    
    print(f"Moving {len(files_to_move)} images from train/{cls_name} to validation/{cls_name}...")
    for file_name in files_to_move:
        src = os.path.join(train_cls_path, file_name)
        dst = os.path.join(valid_cls_path, file_name)
        shutil.move(src, dst)