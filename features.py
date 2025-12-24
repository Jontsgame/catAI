import numpy as np
from PIL import Image, ImageFilter

def extract_features(img):
    img = img.convert("L").resize((64, 64))
    arr = np.array(img) / 255.0

    edges = img.filter(ImageFilter.FIND_EDGES)
    edges = np.array(edges) / 255.0

    return np.array([
        arr.mean(),
        arr.var(),
        edges.mean(),
        abs(arr[:, 1:] - arr[:, :-1]).mean(),
        abs(arr[1:, :] - arr[:-1, :]).mean()
    ])
