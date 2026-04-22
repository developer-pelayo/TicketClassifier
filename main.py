from evaluator import evaluate_predictions, print_evaluation
from classifier import classify_category, classify_urgency, assign_team
import pandas as pd

df = pd.read_csv("data/tickets.csv")

df["ticket_text"] = (df["subject"] + ". " + df["message"]).str.lower()

predicted_categories = []
predicted_urgencies = []
predicted_teams = []

for text in df["ticket_text"]:
    category = classify_category(text)
    urgency = classify_urgency(text, category)
    team = assign_team(category)

    predicted_categories.append(category)
    predicted_urgencies.append(urgency)
    predicted_teams.append(team)

df["predicted_category"] = predicted_categories
df["predicted_urgency"] = predicted_urgencies
df["predicted_team"] = predicted_teams


df = evaluate_predictions(df)
print_evaluation(df)



df.to_csv("output/predictions.csv", index=False)
print("\nArchivo guardado en output/predictions.csv")