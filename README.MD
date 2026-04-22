# AI Ticket Classifier

A simple Python project that classifies customer support tickets by:

- category
- urgency
- assigned team

The project reads a CSV file with support tickets, applies rule-based classification, evaluates prediction accuracy, and exports the results to a new CSV file.

## Features

- Reads ticket data from `data/tickets.csv`
- Combines subject and message into a single text field
- Predicts:
  - `category`
  - `urgency`
  - `assigned_team`
- Evaluates predictions against labeled examples
- Saves output to `output/predictions.csv`
- Includes a simple Streamlit web interface for live ticket classification

## Project structure

```text
TicketClassifier/
├── data/
│   └── tickets.csv
├── output/
│   └── predictions.csv
├── classifier.py
├── evaluator.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md