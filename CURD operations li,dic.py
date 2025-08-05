# CURD operations on list of Dictionary.
students = []
while True:
    print("\nStudents Management System")
    print("1.Add Student")
    print("2.Read Student")
    print("3.UpdateStudent")
    print("4.Delete Student")
    print("5.Students With Marks >80")
    print("6.Exit")

    choice = input("Enter Your Choice:")

    if choice == "1":
        stdId = input("Enter Student Id:")
        stdName = input("Enter Student Name :")
        stdMarks = input("Enter Student Marks:")

        newStudents = {
            "id": stdId,
            "name": stdName,
            "marks": stdMarks
            }
        students.append(newStudents)
        print("New Student Added Success")


    elif choice == "2":
        if not  students:
            print("No Student Data Found....")
        else:
            print("--------Students List-------")
            for stu in students:
                print(f"Id: {stu['id']},Name:{stu['name']},Marks:{stu['marks']}")
            print()
    
    elif choice == "3":
        uId = input("Enter Update Id:")
        found = False
        for std in students :
            if std ["id"] == uId:
                uName = input("Enter Student Name:")
                uMarks = input("Enter Student Marks:")
                if(uName != ""):
                    std["name"] = uName
                if(uName != ""):   
                    std["marks"] = uMarks
                print("Student is Update Success")
                found = True
                break
        if not found:
            print("No Student Found......")

    elif choice == "4":
        dId = input("Enter Delete Id:")
        found = False
        for std in students:
            if std in students:
                if std["id"] == dId:
                    students.remove(std)
                    print("Student is Delete Success")
                    found = True
                    break

        if not found:
             print("No Student Found......")

    elif choice =="5":
         print("Students Scoring More Than 80 Marks:")
         found = False
         for std in students:
             if int(std["marks"])>80:
               (f"Id: {std['id']},Name:{std['name']},Marks:{std['marks']}")
               found = True
         if not found:
             print("No Students Scored More Than 80 Marks.")
             
    elif choice == "6":
         print("Exit Program")
         break
























                
    
            
