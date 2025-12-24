import os
import sys
from PIL import Image
from model import Perceptron
from features import extract_features
from detector import is_cat

# -----------------------
# Argument check
# -----------------------
if len(sys.argv) < 2:
    print("❌ Bitte Bild angeben!")
    print("👉 python main.py test_images/test1.jpg")
    sys.exit(1)

test_image_path = sys.argv[1]

if not os.path.exists(test_image_path):
    print("❌ Datei existiert nicht:", test_image_path)
    sys.exit(1)

# -----------------------
# Modell erstellen
# -----------------------
model = Perceptron(feature_count=5)

# -----------------------
# Training
# -----------------------
def train_folder(path, label):
    for file in os.listdir(path):
        if not file.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        img = Image.open(os.path.join(path, file))
        model.train(extract_features(img), label)

print("🧠 Training startet...")

for _ in range(50):
    train_folder("data/cat", 1)
    train_folder("data/not_cat", -1)

print("✅ Training abgeschlossen!")

# -----------------------
# Testbild prüfen
# -----------------------
score, result = is_cat(model, test_image_path)

print("\n🔍 Ergebnis:")
if result:
    print(f"🐱 Katze erkannt! Score: {score:.2f}")
else:
    print(f"❌ Keine Katze. Score: {score:.2f}")
