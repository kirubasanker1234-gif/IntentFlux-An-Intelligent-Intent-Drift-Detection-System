import numpy as np

def compute_threshold(similarities, k=1.0):
    mean = np.mean(similarities)
    std = np.std(similarities)
    return mean - k * std