# ================================
# Reading CSV files with Python
# Like a real Data Engineer!
# ================================

# Open the CSV file
file = open("sample-data.csv", "r")

# Read all lines
lines = file.readlines()

# Close the file
file.close()

# First line = headers
headers = lines[0].strip().split(",")
print("--- Column Names ---")
print(headers)

# Rest of lines = data
print("\n--- All Employees ---")
for line in lines[1:]:

    # Split each line by comma
    values = line.strip().split(",")

    # Combine headers with values
    row = {}
    for i in range(len(headers)):
        row[headers[i]] = values[i]

    print(row)

# Count rows
total_rows = len(lines) - 1
print("\nTotal employees:", total_rows)