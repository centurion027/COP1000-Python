import csv
import matplotlib.pyplot as plt

# Load data from the CSV file
def load_data():
    records = []

    try:
        with open("data.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["Incidents"] = int(row["Incidents"])
                records.append(row)

        print("Data loaded successfully.")

    except FileNotFoundError:
        print("The data.csv file was not found.")

    return records

# Analyze the cybersecurity incident data
def analyze_data(records):
    incidents = []

    for row in records:
        incidents.append(row["Incidents"])

    count = len(incidents)
    total = sum(incidents)
    average = total / count
    highest = max(incidents)
    lowest = min(incidents)

    for row in records:
        if row["Incidents"] == highest:
            highest_month = row["Month"]

    summary = {
        "count": count,
        "total": total,
        "average": average,
        "highest": highest,
        "lowest": lowest,
        "highest_month": highest_month
    }

    return summary

# Display the records and summary results
def display_results(records, summary):
    print("\nMonthly Cybersecurity Incidents")

    for row in records:
        print(f"{row['Month']}: {row['Incidents']}")

    print("\nData Summary")
    print(f"Number of Records: {summary['count']}")
    print(f"Total Incidents: {summary['total']}")
    print(f"Average Monthly Incidents: {summary['average']:.2f}")
    print(f"Highest Incident Count: {summary['highest']}")
    print(f"Lowest Incident Count: {summary['lowest']}")
    print(f"Month with Most Incidents: {summary['highest_month']}")

# Create a bar chart of monthly cybersecurity incidents
def create_visualization(records):
    months = []
    incidents = []

    for row in records:
        months.append(row["Month"])
        incidents.append(row["Incidents"])

    plt.figure(figsize=(12, 6))
    plt.bar(months, incidents)
    plt.title("Monthly Cybersecurity Incidents")
    plt.xlabel("Month")
    plt.ylabel("Number of Incidents")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("visualization.png")
    plt.show()

data = load_data()

if data:
    summary = analyze_data(data)
    display_results(data, summary)
    create_visualization(data)