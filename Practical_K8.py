# Experiment 8: Count lines and copy the first two lines to another file

with open("input.txt", "r") as file:
    lines = file.readlines()

print("Total number of lines:", len(lines))

first_two_lines = lines[:2]

with open("output.txt", "w") as file:
    file.writelines(first_two_lines)

print("First two lines written successfully to output.txt")
