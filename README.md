Intent Drift Detector Dashboard

This project detects and visualizes intent drift in conversations and provides an interactive Streamlit dashboard for analysis.
It tracks how predicted intents change across conversation turns and highlights drift patterns clearly using tables and charts.

Features

Intent drift detection pipeline

Streamlit dashboard with filters

Drift timeline visualization

Drift distribution pie chart (dynamic & always visible)

CSV export for filtered conversations

Project Folder Structure
intent_drift_detector/
│
├── data/                          # Raw or intermediate data files
│

├── drift/                         # Drift-related outputs or experiments
│

├── venv/                          # Python virtual environment
│

├── __init__.py                    # Package initializer
│

├── app.py                         # Streamlit dashboard application
│

├── backend_test.py                # Backend testing script
│

├── data_preparation.py            # Data cleaning and preprocessing
│

├── prepare_conversations.py       # Conversation formatting and grouping
│

├── label_intents.py               # Intent labeling logic
│

├── detect_intent_drift.py          # Core intent drift detection logic
│

├── run_all.py                     # Runs the full pipeline end-to-end
│

├── test_drift.py                  # Drift detection testing
│

├── test_step3.py                  # Step-wise pipeline testing
│

├── grouped_conversations.csv      # Grouped conversation data
│

├── intent_labeled_conversations.csv # Conversations with labeled intents
│

├── intent_drift_detected.csv       # Final output with drift flags
│

├── archive6.zip                   # Archived files
│

└── README.md                      # Project documentation

Workflow Overview

Prepare and clean conversation data
Label intents for each conversation turn
Detect intent drift across turns
Visualize drift using the Streamlit dashboard

Tech Stack

Python
Streamlit
Pandas
Matplotlib

How to Run the Dashboard

streamlit run app.py


Open the local URL shown in the terminal.

Input Data
The dashboard expects this file:
intent_drift_detected.csv


Required columns:

conversation_id
turn_id

message
predicted_intent
drift (0 = No Drift, 1 = Drift)

Author

Kiruba
