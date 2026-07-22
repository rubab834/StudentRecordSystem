from student_manager import StudentManager


def show_menu():

    print("\n")
    
    print("   STUDENT RECORD MANAGEMENT SYSTEM")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Generate Report")
    print("7. Sort Students by Marks")
    print("8. Display Top 3 Students")
    print("9. Exit")

    
print("\n")

def main():

    manager = StudentManager()

    while True:

        show_menu()

        choice = input(
            "Enter your choice (1-9): "
        ).strip()

        if choice == "1":

            manager.add_student()

        elif choice == "2":

            manager.view_students()

        elif choice == "3":

            manager.search_student()

        elif choice == "4":

            manager.update_student()

        elif choice == "5":

            manager.delete_student()

        elif choice == "6":

            manager.generate_report()

        elif choice == "7":

            manager.sort_by_marks()

        elif choice == "8":

            manager.top_three()

        elif choice == "9":

            print(
                "Thank you for using "
                "Student Record Management System!"
            )

            break

        else:

            print(
                "Invalid choice. "
                "Please enter a number between 1 and 9."
            )


if __name__ == "__main__":
    main()