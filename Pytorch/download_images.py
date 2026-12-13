images = {
    "dog.jpg": "https://github.com/pytorch/hub/raw/master/images/dog.jpg",
    "cat.jpg": "https://upload.wikimedia.org/wikipedia/commons/4/4d/Cat_November_2010-1a.jpg",
    "car.jpg": "https://upload.wikimedia.org/wikipedia/commons/9/9a/2014_Mazda_3_%28BM%29_2.0_sedan_%282015-08-07%29_01.jpg"
}

for filename, url in images.items():
    print(f"Downloading {filename}...")
    urllib.request.urlretrieve(url, filename)

print("All images downloaded!")