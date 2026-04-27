import numpy as np

def preprocess_image(image, target_size=(224, 224)):
    """
    MUST match training preprocessing exactly.
    NO normalization because training used raw pixel values.
    """
    if image.mode != "RGB":
        image = image.convert("RGB")

    image = image.resize(target_size)

    img_array = np.array(image).astype("float32")

    # Shape: (1, 224, 224, 3)
    return img_array[np.newaxis, ...]

