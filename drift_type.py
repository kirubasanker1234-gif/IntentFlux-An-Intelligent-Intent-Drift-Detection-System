import numpy as np

def classify_drift_type(similarities, sudden_drop=0.25):
    """
    similarities: list of cosine similarity scores
    sudden_drop: threshold for detecting sudden drift
    """

    if len(similarities) < 2:
        return "No Drift"

    diffs = np.diff(similarities)

    # Sudden Drift → sharp negative drop
    if np.min(diffs) < -sudden_drop:
        return "Sudden Drift"

    # Gradual Drift → consistent downward trend
    if np.mean(diffs) < -0.05:
        return "Gradual Drift"

    return "No Drift"