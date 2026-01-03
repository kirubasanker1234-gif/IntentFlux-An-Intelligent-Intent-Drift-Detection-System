import pandas as pd
import matplotlib.pyplot as plt
print("Loading labeled intents...")
df = pd.read_csv("intent_labeled_conversations.csv")
print(f"Loaded {len(df)} messages across {df['conversation_id'].nunique()} conversations.\n")
df = df.sort_values(["conversation_id", "turn_id"]).reset_index(drop=True)
df["prev_intent"] = df.groupby("conversation_id")["predicted_intent"].shift()
df["drift"] = (df["predicted_intent"] != df["prev_intent"]).astype(int)
print("Sample drift detection results:")
print(df.head(10))


df.to_csv("intent_drift_detected.csv", index=False)
print("\n Saved drift-labeled data to 'intent_drift_detected.csv'")
print("\n Generating drift visualization for first few conversations...")

for conv_id in df["conversation_id"].unique()[:3]:  # visualize first 3
    sub = df[df["conversation_id"] == conv_id]
    plt.figure(figsize=(8, 2))
    plt.plot(sub["turn_id"], sub["drift"], marker="o", color="red")
    plt.title(f"Intent Drift Timeline - Conversation {conv_id}")
    plt.xlabel("Turn ID")
    plt.ylabel("Drift (1 = change)")
    plt.yticks([0, 1])
    plt.grid(True)
    plt.tight_layout()
    plt.show()

print("\n Drift detection complete!")
