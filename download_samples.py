import urllib.request
import os

def download_images():
    # Create sample_images directory if it doesn't exist
    os.makedirs('sample_images', exist_ok=True)
    
    # List of sample satellite images (public domain / free to use)
    # Using some dummy/placeholder images or public landsat images
    images = [
        {
            'url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/c/c5/Dubai_Palm_Islands_-_Nov_2011.jpg/800px-Dubai_Palm_Islands_-_Nov_2011.jpg',
            'filename': 'dubai_palm.jpg'
        },
        {
            'url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/b/b5/Central_Park_from_air.jpg/800px-Central_Park_from_air.jpg',
            'filename': 'central_park.jpg'
        },
        {
            'url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/1/1d/Satellite_image_of_Lake_Mead_%28May_2000%29.jpg/800px-Satellite_image_of_Lake_Mead_%28May_2000%29.jpg',
            'filename': 'lake_mead.jpg'
        }
    ]
    
    print("Downloading sample images...")
    for img in images:
        filepath = os.path.join('sample_images', img['filename'])
        if not os.path.exists(filepath):
            print(f"Downloading {img['filename']}...")
            try:
                # Add headers to avoid 403 Forbidden from Wikimedia
                req = urllib.request.Request(
                    img['url'], 
                    data=None, 
                    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
                )
                with urllib.request.urlopen(req) as response:
                    with open(filepath, 'wb') as f:
                        f.write(response.read())
                print(f"Saved to {filepath}")
            except Exception as e:
                print(f"Failed to download {img['filename']}: {e}")
        else:
            print(f"{img['filename']} already exists.")
            
    print("Done!")

if __name__ == "__main__":
    download_images()
