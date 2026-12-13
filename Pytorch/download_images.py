import os
import urllib.request

# Get the directory where this script (download_images.py) is located (i.e., .../Pytorch)
script_dir = os.path.dirname(os.path.abspath(__file__))

# Create the 'images' folder directly inside the Pytorch folder
folder_name = os.path.join(script_dir, "images")
os.makedirs(folder_name, exist_ok=True)

# Add a browser User-Agent so Wikimedia allows the download
opener = urllib.request.build_opener()
opener.addheaders = [("User-Agent", "Mozilla/5.0")]
urllib.request.install_opener(opener)

# Verified Wikimedia paths
image_paths = {
    "dog.jpg": (
        "upload.wikimedia.org/wikipedia/commons/d/d9/Collage_of_Nine_Dogs.jpg"
    ),
    "cat.jpg": (
        "upload.wikimedia.org/wikipedia/commons/4/4d/Cat_November_2010-1a.jpg"
    ),
    "car.jpg": "commons.wikimedia.org/wiki/Special:FilePath/Car_by_maker_honda_city,model_i-vtec.jpg",
}

for filename, path in image_paths.items():
  url = f"https://{path}"
  filepath = os.path.join(folder_name, filename)
  print(f"Downloading {filename} to {filepath}...")
  urllib.request.urlretrieve(url, filepath)

print("All images downloaded successfully!")
