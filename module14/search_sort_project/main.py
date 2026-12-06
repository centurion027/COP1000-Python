import csv
import time
import random

# Load numeric values from the CSV file
def load_data():
    data = []

    try:
        with open("data.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                data.append(int(row["Value"]))

        print("Data loaded successfully.")

    except FileNotFoundError:
        print("The data.csv file was not found.")

    return data

# Search for a value using linear search
def linear_search(data, target):
    for value in data:
        if value == target:
            return True

    return False

# Search for a value using binary search
def binary_search(data, target):
    low = 0
    high = len(data) - 1

    while low <= high:
        middle = (low + high) // 2

        if data[middle] == target:
            return True
        elif data[middle] < target:
            low = middle + 1
        else:
            high = middle - 1

    return False

# Sort values using bubble sort
def bubble_sort(data):
    values = data.copy()

    for i in range(len(values)):
        for j in range(len(values) - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]

    return values

# Measure the performance of both sorting methods
def measure_sort_time(data):
    start_time = time.perf_counter()
    bubble_sort(data)
    bubble_time = time.perf_counter() - start_time

    start_time = time.perf_counter()
    sorted(data)
    builtin_time = time.perf_counter() - start_time

    return bubble_time, builtin_time

# Display and save performance results
def display_results(data):
    results = "Searching and Sorting Performance Results\n"

    for size in [100, 500, 1000]:
        if size == 100:
            test_data = data[:100]
        else:
            test_data = []

            for i in range(size):
                test_data.append(random.randint(1, 10000))

        bubble_time, builtin_time = measure_sort_time(test_data)

        results += f"\nDataset Size: {len(test_data)}\n"
        results += f"Bubble Sort: {bubble_time:.8f} seconds\n"
        results += f"Built-In Sort: {builtin_time:.8f} seconds\n"

        if builtin_time < bubble_time:
            results += "Built-In Sort was faster.\n"
        elif bubble_time < builtin_time:
            results += "Bubble Sort was faster.\n"
        else:
            results += "Both sorting times were equal.\n"

    print("\n" + results)

    with open("results.txt", "w") as file:
        file.write(results)

    print("Performance results saved to results.txt.")

data = load_data()

if data:
    print("\nSearching and Sorting Performance Analyzer")
    print(f"Records Loaded: {len(data)}")
    print(f"Minimum Value: {min(data)}")
    print(f"Maximum Value: {max(data)}")

    print("\nSample Original Data:")
    print(data[:10])

    target = int(input("\nEnter a value to search for: "))

    print("\nLinear Search:")

    if linear_search(data, target):
        print(f"{target} was found.")
    else:
        print(f"{target} was not found.")

    sorted_data = sorted(data)

    print("\nBinary Search:")

    if binary_search(sorted_data, target):
        print(f"{target} was found.")
    else:
        print(f"{target} was not found.")

    bubble_sorted = bubble_sort(data)

    print("\nBubble Sort Sample:")
    print(bubble_sorted[:10])

    print("\nBuilt-In Sort Sample:")
    print(sorted_data[:10])

    if bubble_sorted == sorted_data:
        print("\nBoth sorting methods produced the same results.")
    else:
        print("\nThe sorting results do not match.")

    display_results(data)