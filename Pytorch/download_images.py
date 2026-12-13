import os
import urllib.request

folder_name = "images"
os.makedirs(folder_name, exist_ok=True)

# Add a browser User-Agent so Wikimedia allows the download
opener = urllib.request.build_opener()
opener.addheaders = [("User-Agent", "Mozilla/5.0")]
urllib.request.install_opener(opener)

# Verified Wikimedia paths (safe from URL truncation)
image_paths = {
    "dog.jpg": (
        "upload.wikimedia.org/wikipedia/commons/d/d9/Collage_of_Nine_Dogs.jpg"
    ),
    "cat.jpg": (
        "upload.wikimedia.org/wikipedia/commons/4/4d/Cat_November_2010-1a.jpg"
    ),
    "car.jpg": "upload.wikimedia.org/wikipedia/commons/9/9a/2014_Mazda_3_%28BM%29_2.0_sedan_%282015-08-07%29_01.jpg",
}

for filename, path in image_paths.items():
  url = f"https://{path}"
  filepath = os.path.join(folder_name, filename)
  print(f"Downloading {filename} from {url}...")
  urllib.request.urlretrieve(url, filepath)

print("All images downloaded successfully!")
