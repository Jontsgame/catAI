import os
import requests
import time

SAVE_DIR = "data/cat"
TOTAL_IMAGES = 50       # <- HIER einstellen
PER_REQUEST = 10         # max 10 bei der Cat API

os.makedirs(SAVE_DIR, exist_ok=True)

downloaded = 0
counter = 0

while downloaded < TOTAL_IMAGES:
    url = f"https://api.thecatapi.com/v1/images/search?limit={PER_REQUEST}"
    res = requests.get(url)
    data = res.json()

    for item in data:
        if downloaded >= TOTAL_IMAGES:
            break

        img_url = item["url"]
        ext = img_url.split(".")[-1].split("?")[0]
        path = os.path.join(SAVE_DIR, f"cat_{counter}.{ext}")

        img_data = requests.get(img_url).content
        with open(path, "wb") as f:
            f.write(img_data)

        print(f"🐱 gespeichert: {path}")
        downloaded += 1
        counter += 1

    time.sleep(1)  # freundlich zur API 😇

print(f"🎉 Fertig! {downloaded} Katzenbilder geladen.")
