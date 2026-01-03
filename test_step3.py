from drift.drift_detector import detect_drift
similarities = [0.92, 0.89, 0.85, 0.78, 0.60]

drift, threshold, current = detect_drift(similarities)

print("Current Similarity:", current)
print("Adaptive Threshold:", round(threshold, 3))
print("Drift Detected:", drift)