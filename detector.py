from PIL import Image
from features import extract_features

def is_cat(model, image_path):
    img = Image.open(image_path)
    feats = extract_features(img)
    score = model.predict(feats)
    return score, score > 0
