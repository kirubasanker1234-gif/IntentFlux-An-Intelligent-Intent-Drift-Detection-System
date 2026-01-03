import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Intent Drift Detector Dashboard",
    layout="wide"
)
st.title("Intent Drift Detector Dashboard")
df = pd.read_csv("intent_drift_detected.csv")
st.sidebar.header("Filters")
conv_ids = df["conversation_id"].unique()
selected_conv = st.sidebar.selectbox("Select Conversation", conv_ids)
intents = df["predicted_intent"].unique()
selected_intent = st.sidebar.multiselect(
    "Filter by Intent", 
    options=intents, 
    default=intents
)
drift_options = [0, 1]
selected_drift = st.sidebar.multiselect(
    "Filter by Drift", 
    options=drift_options, 
    default=drift_options
)
sub = df[
    (df["conversation_id"] == selected_conv) &
    (df["predicted_intent"].isin(selected_intent)) &
    (df["drift"].isin(selected_drift))
]
st.subheader("Summary Metrics")
col1, col2 = st.columns(2)
col1.metric("Total Turns", len(sub))
col2.metric("Drifts Detected", sub['drift'].sum())
st.subheader("Conversation Messages & Intents")
st.dataframe(sub[["turn_id", "message", "predicted_intent", "drift"]])
st.subheader("Drift Timeline")
fig, ax = plt.subplots()
if len(sub) > 0:
    ax.plot(sub["turn_id"], sub["drift"], marker="o", color="red")
ax.set_title(f"Intent Drift Timeline - Conversation {selected_conv}")
ax.set_xlabel("Turn ID")
ax.set_ylabel("Drift (1 = change)")
st.pyplot(fig)
st.subheader("Overall Drift Summary")
default_counts = {0: 0, 1: 0}
if len(sub) > 0:
    drift_counts = sub['drift'].value_counts().to_dict()
    drift_counts = {**default_counts, **drift_counts}
else:
    drift_counts = default_counts
labels = ["No Drift", "Drift"]
counts = [drift_counts[0], drift_counts[1]]
colors = ["green", "red"]
fig2, ax2 = plt.subplots()
if sum(counts) == 0:
    
    ax2.pie([1], labels=["No Data"], colors=["lightgray"])
else:
    ax2.pie(
        counts,
        labels=labels,
        autopct="%1.1f%%",
        colors=colors
    )
ax2.set_title("Drift Distribution (Filtered)")
st.pyplot(fig2)
st.download_button(
    "Download Selected Conversation CSV",
    sub.to_csv(index=False),
    file_name=f"conversation_{selected_conv}.csv"
)
