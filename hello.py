# ================================
# Python Basics for Data Engineers
# ================================

# 1. VARIABLES - Store data
name       = "Prasanna Kumar"
age        = 25
salary     = 75000.50
is_hired   = True

print("--- Variables ---")
print(name, age, salary, is_hired)

# 2. LIST - Store multiple values
# Like a column in a CSV file!
employees = ["Prasanna", "Rahul", "Priya", "Amit"]
salaries  = [50000, 65000, 70000, 80000]

print("\n--- Lists ---")
print("Employees:", employees)
print("First employee:", employees[0])
print("Total employees:", len(employees))

# 3. LOOP - Go through data
# This is how we process CSV rows!
print("\n--- Loop ---")
for employee in employees:
    print("Processing:", employee)

# 4. IF/ELSE - Make decisions
# This is how we filter data!
print("\n--- Filter High Salaries ---")
for i in range(len(employees)):
    if salaries[i] >= 65000:
        print(employees[i], "earns", salaries[i])

# 5. DICTIONARY - Store related data
# Like one row in a CSV file!
person = {
    "name"      : "Prasanna Kumar",
    "age"       : 25,
    "city"      : "Chennai",
    "salary"    : 75000,
    "department": "Data Engineering"
}

print("\n--- Dictionary ---")
print("Name:"      , person["name"])
print("Department:", person["department"])
print("Salary:"    , person["salary"])