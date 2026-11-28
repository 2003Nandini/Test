import requests
import pandas as pd
import matplotlib.pyplot as plt


# STEP 1: Fetch user information from API

def fetch_users():

    url = "https://jsonplaceholder.typicode.com/users"

    try:

        response = requests.get(url, timeout=15)

        response.raise_for_status()

        users = response.json()

        names = []

        for user in users[:8]:

            names.append(user["name"])

        return names

    except requests.exceptions.RequestException as error:

        print("Error fetching users:", error)

        return []


# STEP 2: Generate sample scores

def generate_scores():

    scores = [78, 85, 91, 67, 88, 74, 95, 82]

    return scores


# STEP 3: Create DataFrame

def create_dataframe(names, scores):

    df = pd.DataFrame({

        "Student Name": names,

        "Score": scores

    })

    return df


# STEP 4: Calculate average score

def calculate_average(df):

    average = df["Score"].mean()

    return average


# STEP 5: Create bar chart

def create_chart(df):

    plt.figure(figsize=(10, 6))

    plt.bar(
        df["Student Name"],
        df["Score"]
    )

    plt.xlabel("Student Name")

    plt.ylabel("Score")

    plt.title("Student Scores Visualization")

    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()

    plt.savefig("scores_chart.png")

    plt.show()


# STEP 6: Main function

def main():

    print("Fetching user information...")

    names = fetch_users()

    if not names:
        print("No user information received.")
        return

    scores = generate_scores()

    df = create_dataframe(names, scores)

    print("\n========== STUDENT DATA ==========\n")

    print(df.to_string(index=False))

    average = calculate_average(df)

    print("\nAverage Score:", round(average, 2))

    create_chart(df)

    print("\nChart saved successfully as scores_chart.png")


if __name__ == "__main__":

    main()