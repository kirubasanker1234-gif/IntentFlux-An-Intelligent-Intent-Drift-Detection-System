
import os

print("Running data preparation...")
os.system("python data_preparation.py")

print("\nLabeling intents...")
os.system("python label_intents.py")

print("\nDetecting intent drift...")
os.system("python detect_intent_drift.py")

print("\nDemo completed!")
