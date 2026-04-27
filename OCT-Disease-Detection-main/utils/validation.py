def is_valid_prediction(results, threshold=70.0):
    return results["confidence"] >= threshold

