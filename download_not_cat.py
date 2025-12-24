import os
import requests
import time

SAVE_DIR = "data/not_cat"
TOTAL_IMAGES = 80      # <- wie viele du willst
PER_REQUEST = 10       # BoringAPI gibt gut in 10er Blöcken

os.makedirs(SAVE_DIR, exist_ok=True)

downloaded = 0
counter = 0

print("🚀 Starte not_cat Download (BoringAPI)…")

while downloaded < TOTAL_IMAGES:
    url = f"https://boringapi.com/api/v1/photos?limit={PER_REQUEST}"
    res = requests.get(url)
    data = res.json()

    for item in data.get("photos", []):
        if downloaded >= TOTAL_IMAGES:
            break

        img_url = item.get("url")
        if not img_url:
            continue

        try:
            img_data = requests.get(img_url, timeout=10).content
            ext = img_url.split(".")[-1].split("?")[0]
            path = os.path.join(SAVE_DIR, f"notcat_{counter}.{ext}")

            with open(path, "wb") as f:
                f.write(img_data)

            print(f"🖼️ gespeichert: {path}")
            downloaded += 1
            counter += 1

        except Exception as e:
            print("⚠️ Fehler:", e)

    time.sleep(0.5)  # API freundlich behandeln 😇

print(f"🎉 Fertig! {downloaded} not_cat Bilder geladen.")
