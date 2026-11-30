# Experiment 9: Convert CSV file into JSON file

import csv
import json

data = []

with open("input.csv", "r", newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        data.append(row)

with open("output.json", "w") as jsonfile:
    json.dump(data, jsonfile, indent=4)

print("CSV converted to JSON successfully.")
