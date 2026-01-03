import pandas as pd
from transformers import pipeline
print("Loading cleaned & grouped conversations...")
df = pd.read_csv("grouped_conversations.csv")
print(f"Loaded {len(df)} grouped conversations.\n")
intents = [
    "Inquiry",        # asking for information
    "Request",        # asking for an action or help
    "Complaint",      # expressing dissatisfaction
    "Frustration",    # showing anger or irritation
    "Gratitude",      # saying thanks
    "Chitchat",       # casual talk or greetings
    "Feedback",       # giving a suggestion or review
    "Other"           # anything else
]

print("Defined intent categories:")
print(intents, "\n")
print("Loading model (this may take a minute)...")
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
print("Model ready!\n")
labeled_data = []

print(" Labeling intents (this can take time depending on dataset size)...")

for idx, row in df.iterrows():
    conv_id = row["conversation_id"]
    try:
        messages = eval(row["conversation"])  # convert string list back to Python list
    except Exception as e:
        print(f"Skipping conversation {conv_id} due to formatting issue: {e}")
        continue

    for turn_id, msg in enumerate(messages, start=1):
        result = classifier(msg, candidate_labels=intents)
        top_intent = result["labels"][0]
        labeled_data.append({
            "conversation_id": conv_id,
            "turn_id": turn_id,
            "message": msg,
            "predicted_intent": top_intent
        })

print("\n Intent labeling complete!")
labeled_df = pd.DataFrame(labeled_data)
labeled_df.to_csv("intent_labeled_conversations.csv", index=False)

print("\n Saved labeled data to 'intent_labeled_conversations.csv'")
print("\nSample output:")
print(labeled_df.head())
