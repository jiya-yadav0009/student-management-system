print("STUDENT MANAGEMENT SYSTEM")

#saving file 
import json
def save_students():
    with open ("students.json", "w") as std:
        json.dump(student_info, std)

def load_students():
    global student_info
    try:
        with open("students.json", "r") as std:
            data = json.load(std)
            student_info = {
    int(roll_no): details
    for roll_no, details in data.items()
}
    except FileNotFoundError:
        print("File doesn't exists.")

student_info = {}
load_students()

def add_student():

    print("Add Student selected!")

    while True:
        print("\nOPTIONS:\n1. Add student\n2. Return to Main Menu")

        try:      #exception handeling 
            choice = int(input("Enter choice (1 or 2):"))
        except ValueError:
            print("Enter valid number.")
            continue

        if choice == 1:
            name =  input("Enter name of the student:")
            student_class = input("Enter class of the student:")
            
            try:  #exception handeling 
                roll_no = int(input("Enter roll no:"))
            except ValueError:
                print("Enter valid number.") 
                continue

            if roll_no in student_info:
                print("roll no already exists.")
            else:
                student_info[roll_no] = [name, student_class]
                print(student_info)

        elif choice == 2:
                break
        else:
            print("Invalid choice no.")


def view_student():

    print("View Students selected!")

    while True:
        print("\nOPTIONS:\n1. View all students\n2. Return to Main Menu")
        #exception handeling
        try:      
            choice = int(input("Enter choice (1 or 2):"))
        except ValueError:
            print("Enter valid number.")
            continue

        if choice == 1:
            if not student_info:
                    print("No student records available!")
            else:
                    print(student_info)
        elif choice == 2:
            break 
        else:
            print("Invalid choice no.")


def search_student():

    print("Search Student selected!")

    while True:
        print("\nOPTIONS:\n1. Search student\n2. Return to Main Menu")
        #exception handeling
        try:       
            choice = int(input("Enter choice (1 or 2):"))
        except ValueError:
            print("Enter valid number.")
            continue

        if choice == 1:
            if not student_info:
                print("No student records available!")
                break
            #exception handeling
            try:      
                search = int(input("Enter roll no:"))
            except ValueError:
                print("Enter valid number.")
                continue
                
            if search in student_info:
                print(student_info[search])
            else:
                print("INVALID roll no!")

        elif choice == 2:
            break 

        else:
            print("Invalid choice no.")


def update_student():

    print('Update Student selected!')
    

    while True:
        print("\nOPTIONS:\n1. Update student\n2. Return to Main Menu")
        #exception handeling
        try:
            choice = int(input("Enter choice (1 or 2):"))
        except ValueError:
            print("Enter valid number.")
            continue
            
        if choice == 1:
            if not student_info:
                print("No student records available!")
                break
            #exception handeling
            try:
                search = int(input("Enter roll no:"))
            except ValueError:
                print("Enter valid number.")
                continue
                
            if search in student_info:
                updated_name = (input("Enter updated name here:"))
                updated_class = input('Enter updated class here:')
                student_info[search][0] = updated_name
                student_info[search][1] = updated_class
                print(student_info)
            else:
                print("INVALID roll no!")

        elif choice == 2:
            break 

        else:
            print("Invalid choice no.")


def delete_student():

    print("Delete Student selected!")
    

    while True:
        print("\nOPTIONS:\n1. Delete student\n2. Return to Main Menu")
        #exception handeling
        try:
            choice = int(input("Enter choice (1 or 2):"))
        except ValueError:
            print("Enter valid number.")
            continue
            
        if choice == 1:
            if not student_info:
                print("No student records available!")
                break
            #exception handeling
            try:
                search = int(input("Enter roll no:"))
            except ValueError:
                print("Enter valid number.")
                continue
                
            if search in student_info:
                del student_info[search]
                print(student_info)
                print("Student removed successfully!")
            else:
                print("INVALID roll no!")

        elif choice == 2:
            break 

        else:
            print("Invalid choice no.")



while True:
    print("MAIN MENU")
    print("Welcome, user.")
    print("What you wanna do today?\n1. Add Student\n2. View all Students\n3. Search Student\n4. Update Student\n5. Delete Student\n6. Exit")
    #exception handeling
    try:
        menu_choice = int(input("Enter function number (1 to 6):"))
    except ValueError:
        print("Enter valid number.")
        continue
    
    if menu_choice == 1:    #add students
       add_student()
       save_students() 

    elif menu_choice == 2:  #view students
        view_student()
        save_students()

    elif menu_choice == 3:  #search students
        search_student()
        save_students()

    elif menu_choice == 4:  #update students
        update_student()
        save_students()

    elif menu_choice == 5:  #delete students
        delete_student()
        save_students()

    elif menu_choice == 6:  #exit!
        break

    else:
        print("Function number out of range. Select again.")

save_students()
