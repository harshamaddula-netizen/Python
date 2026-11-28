students = [
    ("C101", "Akhil", 82, 88),
    ("C102", "Bhavya", 74, 72),
    ("C103", "Charan", 91, 95)
]
event_list = []
available_projectors = 2
while True:
    print("\nSMART CAMPUS MENU")
    print("1. View student details")
    print("2. Check attendance")
    print("3. Register for event")
    print("4. Allocate projector")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1" or choice == "2":
        roll = input("Enter roll number: ")
        found = False
        for student in students:
            if student[0] == roll:
                found = True
                if choice == "1":
                    print("Name:", student[1])
                    print("Marks:", student[2])
                    print("Attendance:", student[3], "%")
                else:

                    if student[3] >= 75:
                        print("Attendance is sufficient")
                    else:
                        print("Attendance is below 75%")
        if found == False:
            print("Student not found")
    elif choice == "3":
        roll = input("Enter roll number: ")
        if roll in event_list:
            print("Already registered")
        else:
            event_list.append(roll)
            print("Event registration successful")
    elif choice == "4":
        if available_projectors > 0:
            available_projectors = available_projectors - 1
            print("Projector allocated")
            print("Projectors left:", available_projectors)
        else:
            print("No projector available")
    elif choice == "5":
        print("Thank you. Program closed.")
        break
    else:
        print("Invalid choice")
