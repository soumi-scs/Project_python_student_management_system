# =====================================================
# PROJECT: STUDENT RESULT MANAGEMENT SYSTEM
# LANGUAGE: PYTHON
# CONCEPTS:
# Data Types, Data Structures, Indexing, Slicing,
# Operators, If-Else-Elif, Nested If, Nested Loops,
# While Loop, Break
# =====================================================


# Fixed Subject Names (Tuple)
subjects = ("English", "Mathematics", "Science",
            "Computer", "History")


# Data Structures
students = []             # List
roll_numbers = set()       # Set
student_names = set()      # Set


# =====================================================
# MAIN MENU
# =====================================================

while True:

    print("\n============================================")
    print("       STUDENT RESULT MANAGEMENT SYSTEM")
    print("============================================")

    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Display First Two Students")
    print("5. Display Last Two Students")
    print("6. Display Failed Students")
    print("7. Exit")

    choice = int(input("\nEnter your choice: "))


    # =================================================
    # OPTION 1: ADD STUDENT
    # =================================================

    if choice == 1:

        print("\n---------- ADD STUDENT ----------")

        name = input("Enter student name: ").strip()
        roll = int(input("Enter roll number: "))
        age = int(input("Enter age: "))
        student_class = input("Enter class: ")

        # Duplicate roll number checking
        if roll in roll_numbers:

            print("Roll number already exists!")

        else:

            # Store marks in a list
            marks = []

            total = 0
            i = 0

            print("\nEnter Subject Marks (0-100)")

            # Collect marks using while loop
            while i < len(subjects):

                mark = int(input(
                    f"Enter marks for {subjects[i]}: "
                ))

                if mark < 0 or mark > 100:

                    print("Invalid marks! Enter between 0 and 100.")

                else:

                    marks.append(mark)
                    total += mark
                    i += 1


            # -----------------------------------------
            # CALCULATE RESULT
            # -----------------------------------------

            average = total / len(subjects)

            percentage = (total / (len(subjects) * 100)) * 100


            # Find highest and lowest marks
            highest = marks[0]
            lowest = marks[0]

            j = 0

            while j < len(marks):

                if marks[j] > highest:
                    highest = marks[j]

                if marks[j] < lowest:
                    lowest = marks[j]

                j += 1


            # -----------------------------------------
            # GRADE CALCULATION USING CONDITIONS
            # -----------------------------------------

            if min(marks) < 40:

                grade = "F"
                result = "Fail"

            elif percentage >= 90:

                grade = "A+"
                result = "Pass"

            elif percentage >= 80:

                grade = "A"
                result = "Pass"

            elif percentage >= 70:

                grade = "B"
                result = "Pass"

            elif percentage >= 60:

                grade = "C"
                result = "Pass"

            elif percentage >= 40:

                grade = "D"
                result = "Pass"

            else:

                grade = "F"
                result = "Fail"


            # -----------------------------------------
            # NESTED IF CONDITION
            # -----------------------------------------

            if result == "Pass":

                if percentage >= 90 and highest >= 90:

                    print("Excellent Performance!")

                else:

                    print("Student Passed Successfully!")

            else:

                print("Student Failed!")
                print("Failed Subjects:")

                k = 0

                while k < len(marks):

                    if marks[k] < 40:

                        print(subjects[k])

                    k += 1


            # -----------------------------------------
            # STORE DETAILS IN DICTIONARY
            # -----------------------------------------

            student = {

                "Name": name,
                "Roll": roll,
                "Age": age,
                "Class": student_class,
                "Marks": marks,
                "Total": total,
                "Average": average,
                "Percentage": percentage,
                "Highest": highest,
                "Lowest": lowest,
                "Grade": grade,
                "Result": result

            }


            # Add dictionary to list
            students.append(student)

            # Add unique values to sets
            roll_numbers.add(roll)
            student_names.add(name)

            print("\nStudent Added Successfully!")


    # =================================================
    # OPTION 2: DISPLAY ALL STUDENTS
    # =================================================

    elif choice == 2:

        if len(students) == 0:

            print("\nNo student records available!")

        else:

            s = 0

            # Outer while loop for students
            while s < len(students):

                print("\n================================")
                print("         STUDENT DETAILS")
                print("================================")

                print("Name:", students[s]["Name"])
                print("Roll Number:", students[s]["Roll"])
                print("Age:", students[s]["Age"])
                print("Class:", students[s]["Class"])

                print("\nSubject-wise Marks:")

                m = 0

                # Inner while loop for subjects
                while m < len(subjects):

                    print(
                        subjects[m],
                        ":",
                        students[s]["Marks"][m]
                    )

                    m += 1

                print("\nTotal:", students[s]["Total"])
                print("Average:", round(students[s]["Average"], 2))
                print("Percentage:", round(students[s]["Percentage"], 2), "%")
                print("Highest Marks:", students[s]["Highest"])
                print("Lowest Marks:", students[s]["Lowest"])
                print("Grade:", students[s]["Grade"])
                print("Result:", students[s]["Result"])

                s += 1


    # =================================================
    # OPTION 3: SEARCH STUDENT
    # =================================================

    elif choice == 3:

        search_roll = int(input("\nEnter roll number to search: "))

        found = None

        i = 0

        while i < len(students):

            if students[i]["Roll"] == search_roll:

                found = students[i]

                break

            i += 1


        if found is None:

            print("Student Not Found!")

        else:

            print("\nStudent Found Successfully!")

            print("Name:", found["Name"])
            print("Roll Number:", found["Roll"])
            print("Age:", found["Age"])
            print("Class:", found["Class"])
            print("Marks:", found["Marks"])
            print("Total:", found["Total"])
            print("Percentage:", round(found["Percentage"], 2), "%")
            print("Grade:", found["Grade"])
            print("Result:", found["Result"])


    # =================================================
    # OPTION 4: DISPLAY FIRST TWO STUDENTS (SLICING)
    # =================================================

    elif choice == 4:

        if len(students) == 0:

            print("No records available!")

        else:

            selected_students = students[:2]

            print("\nFirst Two Students:")

            i = 0

            while i < len(selected_students):

                print("Name:", selected_students[i]["Name"])
                print("Roll:", selected_students[i]["Roll"])
                print("Percentage:", selected_students[i]["Percentage"])

                i += 1


    # =================================================
    # OPTION 5: DISPLAY LAST TWO STUDENTS (SLICING)
    # =================================================

    elif choice == 5:

        if len(students) == 0:

            print("No records available!")

        else:

            selected_students = students[-2:]

            print("\nLast Two Students:")

            i = 0

            while i < len(selected_students):

                print("Name:", selected_students[i]["Name"])
                print("Roll:", selected_students[i]["Roll"])
                print("Percentage:", selected_students[i]["Percentage"])

                i += 1


    # =================================================
    # OPTION 6: DISPLAY FAILED STUDENTS
    # =================================================

    elif choice == 6:

        if len(students) == 0:

            print("No records available!")

        else:

            print("\n---------- FAILED STUDENTS ----------")

            found = False

            i = 0

            while i < len(students):

                if students[i]["Result"] == "Fail":

                    print("Name:", students[i]["Name"])
                    print("Roll:", students[i]["Roll"])
                    print("Percentage:", students[i]["Percentage"])

                    found = True

                i += 1


            if found == False:

                print("No failed students found!")


    # =================================================
    # OPTION 7: EXIT
    # =================================================

    elif choice == 7:

        print("\nThank you for using Student Result Management System!")

        break


    # =================================================
    # INVALID CHOICE
    # =================================================

    else:

        print("\nInvalid Choice! Please select between 1 and 7.")


 
