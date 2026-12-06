# Searching and Sorting Performance Analyzer

## Description
This project loads numeric values from a CSV file and uses different searching and sorting methods. The program measures and compares sorting performance using different dataset sizes and saves the results to a text file.

## Searching Algorithms
- Linear search: Searches each value one at a time until the target is found or the end of the list is reached.
- Binary search: Searches sorted data by repeatedly dividing the search area in half.

## Sorting Algorithms
- Bubble sort: Compares neighboring values and swaps them if they are in the wrong order.
- Python built-in sort: Uses Python's optimized sorting method to sort the values.

## Performance Comparison

| Dataset Size | Bubble Sort (seconds) | Built-In Sort (seconds) |
|---|---|---|
| 100 | 0.00035270 | 0.00001100 |
| 500 | 0.00917850 | 0.00004460 |
| 1000 | 0.03837280 | 0.00008080 |

Python's built-in sort was faster for all three dataset sizes. As the dataset increased, bubble sort took significantly longer to complete.

## Complexity Analysis
Bubble sort becomes slower as the dataset increases because it has to make more comparisons between values.

Binary search requires sorted data because it uses the order of the values to determine which half of the list to search. Binary search is more efficient than linear search for large sorted datasets because it does not have to check every value.

Algorithm efficiency means how much time and resources an algorithm requires to complete a task.

## How to Run the Program
Open the project folder and run:

`python main.py`

Enter a numeric value to search for. The program will display the searching and sorting results and save the performance results to results.txt.

## Python Concepts Used
- Variables
- Lists
- Loops
- Conditional statements
- Functions
- CSV file handling
- Exception handling
- Searching and sorting
- Timing program operations
