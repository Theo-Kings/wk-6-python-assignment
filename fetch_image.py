import os
import requests
from urllib.parse import urlparse
from hashlib import sha256

def is_valid_image(response):
    """Check if the response contains a valid image."""
    content_type = response.headers.get('Content-Type', '').lower()
    return content_type.startswith('image/')

def get_filename_from_url(url):
    """Extract the filename from the URL or generate a unique one."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = sha256(url.encode()).hexdigest() + '.jpg'
    return filename

def fetch_image(url):
    """Fetch and save an image from the provided URL."""
    try:
        # Create the directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes
        
        # Validate the response content type
        if not is_valid_image(response):
            print("✗ The URL does not point to a valid image.")
            return
        
        # Generate a unique filename
        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)
        
        # Check if the image already exists
        if os.path.exists(filepath):
            print(f"✗ The image '{filename}' already exists.")
            return
        
        # Save the image
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
    
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URL from user
    url = input("Please enter the image URL: ")
    fetch_image(url)

if __name__ == "__main__":
    main()
