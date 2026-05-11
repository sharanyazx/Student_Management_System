"""
This module handles all the core student operations like adding, viewing,
searching, updating, and deleting students.
"""

# Importing the Student class structure and data storage functions
from sms.models import Student
from sms.storage import save_data, load_data

# Load existing student data from the JSON file when the program starts
students = load_data()


def add_student():
    """Prompts the user for details and adds a new student to the list."""
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    marks = float(input("Enter marks: "))

    # Create a new Student object and append it to the list
    students.append(Student(name, age, marks))
    print("✅ Added")


def view_students():
    """Displays all students currently in the list."""
    for s in students:
        print(s.name, s.age, s.marks)


def search_student():
    """Searches for a student by name (case-insensitive) and displays their details."""
    name = input("Enter name: ")

    for s in students:
        if s.name.lower() == name.lower():
            print(s.name, s.age, s.marks)
            return

    print("❌ Not found")


def update_marks():
    """Finds a student by name and allows updating their marks."""
    name = input("Enter name: ")

    for s in students:
        if s.name.lower() == name.lower():
            s.marks = float(input("New marks: "))
            print("✅ Updated")
            return

    print("❌ Not found")


def delete_student():
    """Removes a student from the list by their name."""
    global students
    name = input("Enter name: ")

    # Rebuild the list, keeping only students whose names don't match the input
    students = [s for s in students if s.name.lower() != name.lower()]
    print("✅ Deleted")