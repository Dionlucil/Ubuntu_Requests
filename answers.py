import requests
import os
import hashlib
from urllib.parse import urlparse

def fetch_image(url):
    """Fetch and save a single image from the provided URL."""
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise exception for bad HTTP status codes

        # ✅ Safety check: ensure content is an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return

        # ✅ Safety check: limit file size (5 MB max for this example)
        content_length = response.headers.get("Content-Length")
        if content_length and int(content_length) > 5_000_000:
            print(f"✗ Skipped (file too large): {url}")
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Default filename if missing
        if not filename:
            filename = "downloaded_image.jpg"

        # ✅ Prevent duplicates using a hash of file content
        file_hash = hashlib.md5(response.content).hexdigest()[:8]
        name, ext = os.path.splitext(filename)
        filename = f"{name}_{file_hash}{ext or '.jpg'}"

        filepath = os.path.join("Fetched_Images", filename)

        # Save the image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Allow multiple URLs (comma-separated)
    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
