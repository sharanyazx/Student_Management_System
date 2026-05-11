"""
Main entry point for the Student Management System.
This file handles the user interface and menu loop.
"""

# Import all student operations (add, view, search, etc.)
from sms.operations import *
# Import the function to save data to the JSON file
from sms.storage import save_data


def main():
    """Runs the main interactive menu for the application."""
    # Start an infinite loop to keep the program running until the user chooses to exit
    while True:
        # Display the menu options
        print("\n1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit")

        # Get the user's choice
        ch = input("Choice: ")

        # Execute the corresponding function based on the user's choice
        if ch == "1":
            add_student()
        elif ch == "2":
            view_students()
        elif ch == "3":
            search_student()
        elif ch == "4":
            update_marks()
        elif ch == "5":
            delete_student()
        elif ch == "6":
            # Save the current state of the students list before exiting
            save_data(students)
            # Break out of the infinite loop to end the program
            break
        else:
            # Handle invalid inputs gracefully
            print("Invalid choice")


# Check if this script is being run directly (not imported as a module)
if __name__ == "__main__":
    main()