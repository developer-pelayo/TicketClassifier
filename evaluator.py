def evaluate_predictions(df):
    df["category_match"] = df["category"] == df["predicted_category"]
    df["urgency_match"] = df["urgency"] == df["predicted_urgency"]
    df["team_match"] = df["assigned_team"] == df["predicted_team"]

    df["full_match"] = (
        df["category_match"] &
        df["urgency_match"] &
        df["team_match"]
    )

    return df


def print_evaluation(df):
    print("\nAccuracy category:", df["category_match"].mean())
    print("Accuracy urgency:", df["urgency_match"].mean())
    print("Accuracy team:", df["team_match"].mean())
    print("Accuracy full:", df["full_match"].mean())

    print("\nTickets con fallo:")
    print(df.loc[df["full_match"] == False, [
        "ticket_id",
        "subject",
        "category",
        "predicted_category",
        "urgency",
        "predicted_urgency",
        "assigned_team",
        "predicted_team"
    ]])