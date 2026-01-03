

import pandas as pd
import re
df = pd.read_csv("data/sample.csv")
if "conversation_id" not in df.columns:
    df["conversation_id"] = df["in_response_to_tweet_id"].fillna(df["tweet_id"])
user_df = df[["author_id", "created_at", "text", "response_tweet_id", "in_response_to_tweet_id", "conversation_id"]].copy()
user_df = user_df.sort_values(["conversation_id", "created_at"])
def clean_text(text):
    if pd.isna(text):
        return ""
    text = str(text)
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#\w+", "", text)
    text = re.sub(r"[^A-Za-z0-9\s\.,!?]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

user_df["clean_text"] = user_df["text"].apply(clean_text)
grouped = (
    user_df.groupby("conversation_id")["clean_text"]
    .apply(list)
    .reset_index()
    .rename(columns={"clean_text": "conversation"})
)

print("\n Sample of grouped conversations:\n")
for i in range(min(5, len(grouped))):
    print(f"Conversation ID: {grouped.iloc[i]['conversation_id']}")
    print(grouped.iloc[i]["conversation"])
    print("-" * 80)

grouped.to_csv("grouped_conversations.csv", index=False)
print("\n Saved grouped & cleaned conversations to 'grouped_conversations.csv'")
