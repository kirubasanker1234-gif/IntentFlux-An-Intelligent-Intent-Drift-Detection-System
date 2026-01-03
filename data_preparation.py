
import pandas as pd
import zipfile
import os
zip_path = "archive6.zip" 
extract_path = "data"
if not os.path.exists(extract_path):
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_path)
        print(f"Extracted all files to '{extract_path}/' folder.")
else:
    print(f"Folder '{extract_path}/' already exists — skipping extraction.")
files = os.listdir(extract_path)
print("\n Files found inside 'data/':")
for f in files:
    print("   •", f)
csv_files = [f for f in files if f.endswith(".csv")]
if not csv_files:
    raise FileNotFoundError("No CSV file found inside the zip folder.")
csv_file = csv_files[0]
csv_path = os.path.join(extract_path, csv_file)
print(f"\n Loading dataset from: {csv_path}")
df = pd.read_csv(csv_path)
print("\nDataset loaded successfully!")
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
user_df = df[df["inbound"] == True].copy()
if "conversation_id" not in df.columns:
    print("\n'conversation_id' not found — generating synthetic IDs.")
    user_df["conversation_id"] = user_df["in_response_to_tweet_id"].fillna(user_df["tweet_id"])
cols = ["author_id", "created_at", "text",
        "response_tweet_id", "in_response_to_tweet_id", "conversation_id"]
user_df = user_df[cols]
user_df.reset_index(drop=True, inplace=True)
print("\nSample of user messages:")
print(user_df.head(10))
print("\nTop 10 longest conversations:")
conv_counts = user_df.groupby("conversation_id").size().sort_values(ascending=False)
print(conv_counts.head(10))

print("\nDataset filtering complete! You now have only user messages.")

