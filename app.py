# Students management system

print("__________ Student Management System___________")
students = []
while True:
    print("How To Your Task - \n A- Add Student \n B- Show All Students Data \n C- Show Custom Student Data \n D- Delete Student Data \n E- Quit Program")
    task = input("Choose One Option: ").upper()
    if task == 'A':
        print("----------Add Student Data-----------")
        Student_Name = input("Enter Student Name: ")
        Roll_No = int(input("Student Roll No.: "))
        Student_Marks = input("Enter Student Marks Hindi,English,Math,Physics,Chemistry: ")
        marks = []
        marks = [int(mark) for mark in Student_Marks.split(",")]
        
        Student_Data = {
            "name":Student_Name,
            "Roll_No":Roll_No,
            "Marks":marks
        }
        students.append(Student_Data)
        print("Student added Successfully")
    elif task == "B":
        print("--------Student Data---------")
        for student in students:
            print(f'Student Name = {student["name"]}\n Roll No - {student["Roll_No"]} \n Marks is {student["Marks"]}')
    elif task == "C":
        print("--------Student Data---------")
        Custom_Student = input("Enter Student Name: ")
        for student in students:
            if Custom_Student == student["name"]:
                print(f'Student name is {student["name"]} \n Roll No - {student["Roll_No"]}\n and Marks - {student["Marks"]}')
    elif task == "D":
        print('---------- Delete Student Data-----------')
        Delete_Student = input("Enter Student Name: ")
        for student in students:
            if Delete_Student == student["name"]:
                students = [s for s in students if s["name"] != Delete_Student]
                print(f'Student Name = {student["name"]}\n Roll No - {student["Roll_No"]} \n Marks is {student["Marks"]}')
    elif task == "E":
        break

    if input("Program Continue Yes/No").upper() == "YES":
        continue
    else:
        print("Programm Exiting...")
        break