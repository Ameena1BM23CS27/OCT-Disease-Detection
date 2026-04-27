import numpy as np
from config.constants import CLASS_NAMES

def predict_disease(model, processed_image):
    predictions = model.predict(processed_image, verbose=0)[0]
    idx = np.argmax(predictions)

    return {
        "predicted_class": CLASS_NAMES[idx],
        "confidence": predictions[idx] * 100,
        "all_probabilities": {
            CLASS_NAMES[i]: predictions[i] * 100
            for i in range(len(CLASS_NAMES))
        }
    }
