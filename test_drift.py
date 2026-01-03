from detect_intent_drift import detect_drift

sim = 0.65
drift = detect_drift(sim, threshold=0.7)

print("Similarity:", sim)
print("Drift Detected:", drift)
