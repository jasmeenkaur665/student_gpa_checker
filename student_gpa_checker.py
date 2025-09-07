# -----------------------------------------------------------
# Author: Jasmeen Kaur
# File Name: student_gpa_checker.py
# Description: Accepts student names and GPA and reports
# Dean's List (>= 3.5) or Honor Roll (>= 3.25).
# Stops when last name 'ZZZ' is entered (any case).
# -----------------------------------------------------------

while True:
    last_name = input("Enter student's LAST name (or 'ZZZ' to quit): ").strip()
    if last_name.upper() == "ZZZ":
        print("Program ended.")
        break

    first_name = input("Enter student's FIRST name: ").strip()

    # Get GPA safely as a float
    try:
        gpa = float(input("Enter student's GPA (e.g., 3.45): ").strip())
    except ValueError:
        print("Invalid GPA. Please enter a numeric value.\n")
        continue

    # Decisions (use elif so Dean's List doesn't also print Honor Roll)
    if gpa >= 3.5:
        print(f"{first_name} {last_name} has made the Dean's List.\n")
    elif gpa >= 3.25:
        print(f"{first_name} {last_name} has made the Honor Roll.\n")
    else:
        print(f"{first_name} {last_name} did not qualify.\n")