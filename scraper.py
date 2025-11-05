import os
import re
import hashlib
import requests
from bs4 import BeautifulSoup
from typing import List, Dict
from urllib.parse import urlparse, parse_qs
import json


class AmazonImageScraper:
    def __init__(self, base_dir: str = "product_images"):
        self.base_dir = base_dir
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }

        if not os.path.exists(base_dir):
            os.makedirs(base_dir)

    def generate_product_id(self, url: str) -> str:
        """Generate a unique folder name based on the URL"""
        # Try to extract ASIN from URL
        asin_match = re.search(r'/dp/([A-Z0-9]{10})', url)
        if asin_match:
            return asin_match.group(1)

        # Fallback: use hash of URL
        return hashlib.md5(url.encode()).hexdigest()[:10]

    def fetch_page(self, url: str) -> str:
        """Fetch the HTML content of the Amazon product page"""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.text
        except Exception as e:
            raise Exception(f"Error fetching page: {str(e)}")

    def extract_image_urls(self, html: str) -> List[str]:
        """Extract all product image URLs from the page"""
        soup = BeautifulSoup(html, 'lxml')
        image_urls = set()

        # Method 1: Find images in the image block
        img_block = soup.find('div', {'id': 'imageBlock'})
        if img_block:
            imgs = img_block.find_all('img')
            for img in imgs:
                src = img.get('src', '')
                if src and 'amazon.com' in src:
                    # Replace small image with large version
                    large_img = re.sub(r'._.*_\.', '.', src)
                    image_urls.add(large_img)

        # Method 2: Find images in data attributes
        img_elements = soup.find_all('img', {'data-old-hires': True})
        for img in img_elements:
            image_urls.add(img['data-old-hires'])

        # Method 3: Find in landingImage
        landing_img = soup.find('img', {'id': 'landingImage'})
        if landing_img:
            src = landing_img.get('data-old-hires') or landing_img.get('src', '')
            if src:
                large_img = re.sub(r'._.*_\.', '.', src)
                image_urls.add(large_img)

        # Method 4: Search for image data in script tags
        scripts = soup.find_all('script', {'type': 'text/javascript'})
        for script in scripts:
            if script.string and 'imageGalleryData' in script.string:
                # Try to extract URLs from JSON-like data
                matches = re.findall(r'"(https://[^"]*amazon\.com[^"]*\.(jpg|jpeg|png))"', script.string)
                for match in matches:
                    url = match[0]
                    # Get high-res version
                    large_img = re.sub(r'._.*_\.', '.', url)
                    image_urls.add(large_img)

        # Method 5: Look for altImages in JSON data
        for script in scripts:
            if script.string and ('colorImages' in script.string or 'altImages' in script.string):
                try:
                    # Try to find JSON data
                    json_match = re.search(r"'colorImages':\s*(\{.*?\})\s*,", script.string)
                    if json_match:
                        json_str = json_match.group(1)
                        # Extract URLs from the JSON-like structure
                        urls = re.findall(r'"large":"(https://[^"]*)"', json_str)
                        image_urls.update(urls)
                except:
                    pass

        return list(image_urls)

    def download_image(self, url: str, save_path: str) -> bool:
        """Download a single image"""
        try:
            response = requests.get(url, headers=self.headers, timeout=15, stream=True)
            response.raise_for_status()

            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)

            return True
        except Exception as e:
            print(f"Error downloading {url}: {str(e)}")
            return False

    def scrape_product(self, url: str) -> Dict:
        """Main method to scrape and download all images from a product"""
        try:
            # Generate product folder
            product_id = self.generate_product_id(url)
            product_dir = os.path.join(self.base_dir, product_id)

            if not os.path.exists(product_dir):
                os.makedirs(product_dir)

            # Fetch page
            html = self.fetch_page(url)

            # Extract image URLs
            image_urls = self.extract_image_urls(html)

            if not image_urls:
                return {
                    "success": False,
                    "error": "No images found on the page",
                    "product_id": product_id
                }

            # Download images
            downloaded = []
            for idx, img_url in enumerate(image_urls, 1):
                # Get file extension
                ext = 'jpg'
                if '.png' in img_url.lower():
                    ext = 'png'
                elif '.jpeg' in img_url.lower():
                    ext = 'jpeg'

                filename = f"image_{idx}.{ext}"
                save_path = os.path.join(product_dir, filename)

                if self.download_image(img_url, save_path):
                    downloaded.append({
                        "filename": filename,
                        "url": img_url
                    })

            return {
                "success": True,
                "product_id": product_id,
                "directory": product_dir,
                "total_images": len(image_urls),
                "downloaded_images": len(downloaded),
                "images": downloaded
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
