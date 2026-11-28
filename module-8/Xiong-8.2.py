# Joshua Xiong
# Module 8.2 Assignment
# 11/28/26

import json
import os

# Always look for the JSON file in the same folder as this script
FILENAME = os.path.join(os.path.dirname(
    os.path.abspath(__file__)), "Student.json")


def print_students(students):
    """Loop through the student list and print each student."""
    for student in students:
        print("{}, {} : ID = {} , Email = {}".format(
            student["L_Name"],
            student["F_Name"],
            student["Student_ID"],
            student["Email"]
        ))


def main():
    # Load the JSON file into a Python list
    with open(FILENAME, "r") as file:
        students = json.load(file)

    # Original list
    print("This is the original Student list:")
    print_students(students)

    # Add my own record using append()
    students.append({
        "F_Name": "Joshua",
        "L_Name": "Xiong",
        "Student_ID": 12345,          # fictional ID
        "Email": "jxiong@gmail.com"   # fictional email
    })

    # Updated list
    print("\nThis is the updated Student list:")
    print_students(students)

    # Write the updated list back to the JSON file
    with open(FILENAME, "w") as file:
        json.dump(students, file, indent=4)

    print("\nThe Student.json file has been updated.")


if __name__ == "__main__":
    main()
