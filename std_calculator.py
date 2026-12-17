# ===========================================================
#              STUDENT GRADE CALCULATOR
# ===========================================================

# Tuple: Stores fixed subject names
SUBJECTS = ("Python", "Mathematics", "English", "Physics", "Data Analytics")

# Dictionary: Stores all student records
students = {}


# ------------------------------------------------------------
# FUNCTION 1: Calculate grade based on average marks
# ------------------------------------------------------------
def calculate_grade(average):

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# ------------------------------------------------------------
# FUNCTION 2: Calculate student results
# ------------------------------------------------------------
def calculate_result(marks):

    total = sum(marks)
    average = total / len(marks)

    highest = max(marks)
    lowest = min(marks)

    grade = calculate_grade(average)

    if lowest >= 40:
        status = "PASS"
    else:
        status = "FAIL"

    return total, average, highest, lowest, grade, status


# ------------------------------------------------------------
# FUNCTION 3: Add a new student (with strict validations)
# ------------------------------------------------------------
def add_student():

    while True:
        roll_no = input("\nEnter Student Roll Number: ").strip()
        if roll_no == "":
            print("Roll Number cannot be empty! Please try again.")
            continue
        if roll_no in students:
            print("Duplicate Roll Number! A student with this record already exists.")
            return
        break

    while True:
        name = input("Enter Student Name: ").strip()
        if name == "":
            print("Name cannot be empty!")
            continue
        if name.isdigit():
            print("Student name cannot contain only numbers! Please enter a valid name.")
            continue
        break

    marks = []

    print("\nEnter marks for each subject (0-100):")

    # For loop: Collect marks subject by subject with retry validation
    for subject in SUBJECTS:
        while True:
            try:
                mark = float(input(f"Enter {subject} marks: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid numeric value.")

    # Collect attendance with retry validation
    while True:
        try:
            attendance = float(input("Enter attendance percentage (0-100): "))
            if 0 <= attendance <= 100:
                break
            else:
                print("Attendance percentage must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid numeric value.")

    # Dictionary: Store student information
    students[roll_no] = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }

    print("\nStudent added successfully!")


# ------------------------------------------------------------
# FUNCTION 4: Display individual student result
# ------------------------------------------------------------
def display_student():

    roll_no = input("\nEnter Roll Number: ").strip()

    if roll_no not in students:
        print("Student not found! Please check the roll number and try again.")
        return

    student = students[roll_no]

    name = student["name"]
    marks = student["marks"]
    attendance = student.get("attendance", 0.0)

    total, average, highest, lowest, grade, status = calculate_result(marks)
    exam_eligibility = "ELIGIBLE" if attendance >= 75.0 else "NOT ELIGIBLE (Attendance below 75%)"

    print("\n========== STUDENT RESULT ==========")

    print("Roll Number :", roll_no)
    print("Name        :", name)
    print("Attendance  :", f"{attendance}%")
    print("Exam Status :", exam_eligibility)

    print("\nSubject-wise Marks:")

    # Loop through tuple and list together
    for i in range(len(SUBJECTS)):
        print(f"{SUBJECTS[i]:20} : {marks[i]}")

    print("------------------------------------")
    print("Total Marks :", total, "/", len(SUBJECTS) * 100)
    print("Average     :", round(average, 2))
    print("Highest     :", highest)
    print("Lowest      :", lowest)
    print("Grade       :", grade)
    print("Result      :", status)
    print("===================================")


# ------------------------------------------------------------
# FUNCTION 5: Display all students
# ------------------------------------------------------------
def display_all_students():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n================ ALL STUDENTS ==================")

    print(f"{'Roll No':12}{'Name':20}{'Average':12}{'Grade':10}{'Status'}")

    print("-" * 65)

    # Dictionary loop
    for roll_no, student in students.items():

        marks = student["marks"]

        total, average, highest, lowest, grade, status = calculate_result(marks)

        print(f"{roll_no:12}{student['name']:20}{average:<12.2f}{grade:10}{status}")

    print("=" * 65)


# ------------------------------------------------------------
# FUNCTION 6: Class performance analysis
# ------------------------------------------------------------
def class_analysis():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    averages = []

    # Collect every student's average
    for student in students.values():

        result = calculate_result(student["marks"])
        averages.append(result[1])

    class_average = sum(averages) / len(averages)

    highest_average = max(averages)
    lowest_average = min(averages)

    passed = 0
    failed = 0

    # Count pass and fail students
    for average in averages:

        if average >= 40:
            passed += 1
        else:
            failed += 1

    total_students = len(students)

    pass_percentage = (passed / total_students) * 100

    print("\n========== CLASS PERFORMANCE ==========")

    print("Total Students :", total_students)
    print("Class Average  :", round(class_average, 2))
    print("Highest Average:", highest_average)
    print("Lowest Average :", lowest_average)
    print("Passed         :", passed)
    print("Failed         :", failed)
    print("Pass Percentage:", round(pass_percentage, 2), "%")

    print("=======================================")


# ------------------------------------------------------------
# FUNCTION 7: Find the class topper
# ------------------------------------------------------------
def find_topper():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    topper_roll = ""
    topper_average = -1

    for roll_no, student in students.items():

        result = calculate_result(student["marks"])
        average = result[1]

        if average > topper_average:
            topper_average = average
            topper_roll = roll_no

    topper = students[topper_roll]

    print("\n========== CLASS TOPPER ==========")
    print("Roll Number :", topper_roll)
    print("Name        :", topper["name"])
    print("Average     :", round(topper_average, 2))
    print("Grade       :", calculate_grade(topper_average))
    print("==================================")


# ------------------------------------------------------------
# FUNCTION 8: Delete a student record
# ------------------------------------------------------------
def delete_student():

    roll_no = input("\nEnter Roll Number to delete: ").strip()

    if roll_no in students:

        del students[roll_no]

        print("Student record deleted successfully!")

    else:
        print("Student not found!")


# ------------------------------------------------------------
# FUNCTION 9: Update Student marks
# ------------------------------------------------------------
def update_marks():
    roll_no = input("\nEnter Roll Number to update marks: ").strip()

    if roll_no not in students:
        print("Student not found!")
        return

    student = students[roll_no]
    print(f"Updating marks for {student['name']}...")

    new_marks = []
    for subject in SUBJECTS:
        while True:
            try:
                mark = float(input(f"Enter new {subject} marks: "))
                if 0 <= mark <= 100:
                    new_marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    student["marks"] = new_marks
    print("Marks updated successfully!")

# ------------------------------------------------------------
# FUNCTION 10: Subject-Wise Performance Analysis
# ------------------------------------------------------------
def subject_analysis():
    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n================ SUBJECT-WISE PERFORMANCE ================")

    for i, subject in enumerate(SUBJECTS):
        subject_marks = []
        highest_mark = -1
        topper_name = "N/A"
        passed_count = 0
        failed_count = 0

        for student in students.values():
            mark = student["marks"][i]
            subject_marks.append(mark)

            if mark > highest_mark:
                highest_mark = mark
                topper_name = student["name"]

            if mark >= 40:
                passed_count += 1
            else:
                failed_count += 1

        avg_mark = sum(subject_marks) / len(subject_marks)
        lowest_mark = min(subject_marks)

        print(f"Subject: {subject}")
        print(f"  Average Marks: {round(avg_mark, 2)}")
        print(f"  Highest Marks: {highest_mark} (Scored by: {topper_name})")
        print(f"  Lowest Marks : {lowest_mark}")
        print(f"  Passed       : {passed_count}")
        print(f"  Failed       : {failed_count}")
        print("-" * 58)
    print("==========================================================")

# ------------------------------------------------------------
# FUNCTION 11: Student Ranking System
# ------------------------------------------------------------
def student_ranking():
    if len(students) == 0:
        print("\nNo student records available!")
        return

    # Gather students along with their averages and grades
    ranking_list = []
    for roll_no, student in students.items():
        _, average, _, _, grade, _ = calculate_result(student["marks"])
        ranking_list.append({
            "roll_no": roll_no,
            "name": student["name"],
            "average": average,
            "grade": grade
        })

    # Sort by average in descending order
    ranking_list.sort(key=lambda x: x["average"], reverse=True)

    print("\n================ STUDENT RANKINGS ================")
    print(f"{'Rank':6}{'Roll No':12}{'Name':20}{'Average':12}{'Grade'}")
    print("-" * 58)

    # Apply competition ranking (1224 scheme)
    current_rank = 1
    for i, item in enumerate(ranking_list):
        if i > 0 and item["average"] < ranking_list[i-1]["average"]:
            current_rank = i + 1
        print(f"{current_rank:<6}{item['roll_no']:12}{item['name']:20}{item['average']:<12.2f}{item['grade']}")

    print("==================================================")

# ------------------------------------------------------------
# FUNCTION 12: Scholarship Eligibility Checker
# ------------------------------------------------------------
def scholarship_checker():
    if len(students) == 0:
        print("\nNo student records available!")
        return

    eligible_students = []

    # Check criteria for every student
    for roll_no, student in students.items():
        marks = student["marks"]
        total, average, highest, lowest, grade, status = calculate_result(marks)

        # Conditions:
        # 1. Overall average must be at least 85
        # 2. Mathematics marks (index 1 in SUBJECTS) must be at least 80
        # 3. Python marks (index 0 in SUBJECTS) must be at least 80
        # 4. Status must be PASS (passing all subjects, lowest mark >= 40)
        math_index = SUBJECTS.index("Mathematics")
        python_index = SUBJECTS.index("Python")

        maths_eligible = marks[math_index] >= 80
        python_eligible = marks[python_index] >= 80
        average_eligible = average >= 85
        pass_all_subjects = status == "PASS"

        if average_eligible and maths_eligible and python_eligible and pass_all_subjects:
            eligible_students.append({
                "roll_no": roll_no,
                "name": student["name"],
                "average": average,
                "python": marks[python_index],
                "maths": marks[math_index]
            })

    print("\n================ SCHOLARSHIP ELIGIBILITY ================")
    if len(eligible_students) == 0:
        print("No students are eligible for a scholarship.")
    else:
        print(f"{'Roll No':12}{'Name':20}{'Average':12}{'Python':10}{'Maths'}")
        print("-" * 59)
        for student in eligible_students:
            print(f"{student['roll_no']:12}{student['name']:20}{student['average']:<12.2f}{student['python']:<10.1f}{student['maths']:.1f}")
    print("=========================================================")

# ------------------------------------------------------------
# FUNCTION 13: Re-Examination Management
# ------------------------------------------------------------
def re_examination():
    if len(students) == 0:
        print("\nNo student records available!")
        return

    failed_students_exist = False
    print("\n================ FAILED STUDENTS & SUBJECTS ================")

    # Display student name and their failed subjects
    for roll_no, student in students.items():
        failed_subs = []
        for i, subject in enumerate(SUBJECTS):
            if student["marks"][i] < 40:
                failed_subs.append(f"{subject} ({student['marks'][i]})")
        if len(failed_subs) > 0:
            failed_students_exist = True
            print(f"Roll No: {roll_no:10} | Name: {student['name']:20} | Failed in: {', '.join(failed_subs)}")

    if not failed_students_exist:
        print("No students have failed in any subjects!")
        print("============================================================")
        return
    print("============================================================")

    roll_no = input("\nEnter Student Roll Number to update re-examination marks: ").strip()
    if roll_no not in students:
        print("Student not found!")
        return

    student = students[roll_no]
    marks = student["marks"]
    has_failed = False

    for mark in marks:
        if mark < 40:
            has_failed = True
            break

    if not has_failed:
        print("This student has not failed in any subject!")
        return

    print(f"\nUpdating re-examination marks for {student['name']}:")
    for i, subject in enumerate(SUBJECTS):
        if marks[i] < 40:
            while True:
                try:
                    new_mark = float(input(f"Enter new marks for {subject} (previously {marks[i]}): "))
                    if 0 <= new_mark <= 100:
                        marks[i] = new_mark
                        break
                    else:
                        print("Marks must be between 0 and 100.")
                except ValueError:
                    print("Please enter a valid number.")

    # Recalculate results
    total, average, highest, lowest, grade, status = calculate_result(marks)
    print("\n========== UPDATED STUDENT RESULT ==========")
    print("Roll Number :", roll_no)
    print("Name        :", student["name"])
    print("New Average :", round(average, 2))
    print("New Grade   :", grade)
    print("New Status  :", status)
    print("============================================")

# ------------------------------------------------------------
# FUNCTION 14: Student Performance Comparison
# ------------------------------------------------------------
def compare_students():
    if len(students) < 2:
        print("\nAt least two student records are needed to perform a comparison!")
        return

    roll_1 = input("\nEnter Roll Number of the First Student: ").strip()
    if roll_1 not in students:
        print("First student not found!")
        return

    roll_2 = input("Enter Roll Number of the Second Student: ").strip()
    if roll_2 not in students:
        print("Second student not found!")
        return

    if roll_1 == roll_2:
        print("Cannot compare a student with themselves! Please enter two different roll numbers.")
        return

    s1 = students[roll_1]
    s2 = students[roll_2]

    marks1 = s1["marks"]
    marks2 = s2["marks"]

    _, avg1, _, _, grade1, status1 = calculate_result(marks1)
    _, avg2, _, _, grade2, status2 = calculate_result(marks2)

    print("\n================ PERFORMANCE COMPARISON ================")
    print(f"{'Subject':20} | {s1['name'][:15]:15} | {s2['name'][:15]:15} | Better Performance")
    print("-" * 72)

    for i, subject in enumerate(SUBJECTS):
        m1 = marks1[i]
        m2 = marks2[i]
        if m1 > m2:
            better = s1["name"]
        elif m2 > m1:
            better = s2["name"]
        else:
            better = "Tie"
        print(f"{subject:20} | {m1:<15.1f} | {m2:<15.1f} | {better}")

    print("-" * 72)
    print(f"{'Overall Average':20} | {avg1:<15.2f} | {avg2:<15.2f} |")
    print(f"{'Grade / Status':20} | {grade1 + ' (' + status1 + ')':15} | {grade2 + ' (' + status2 + ')':15} |")
    print("========================================================")

    if avg1 > avg2:
        print(f"Overall Better Performer: {s1['name']} (Roll No: {roll_1})!")
    elif avg2 > avg1:
        print(f"Overall Better Performer: {s2['name']} (Roll No: {roll_2})!")
    else:
        print("Both students have identical overall performance averages!")
    print("========================================================")

# ------------------------------------------------------------
# FUNCTION 15: Attendance Based Eligibility
# ------------------------------------------------------------
def attendance_eligibility():
    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n================ ATTENDANCE ELIGIBILITY ================")
    print(f"{'Roll No':12}{'Name':20}{'Attendance':15}{'Exam Eligibility'}")
    print("-" * 65)

    for roll_no, student in students.items():
        att = student.get("attendance", 0.0)
        status = "ELIGIBLE" if att >= 75.0 else "NOT ELIGIBLE"
        print(f"{roll_no:12}{student['name']:20}{att:<15.1f}%{status}")
    print("========================================================")

# ------------------------------------------------------------
# FUNCTION 16: Data Validation and Duplicate Prevention Overview
# ------------------------------------------------------------
def validate_data():
    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n================ DATABASE VALIDATION REPORT ================")
    invalid_records_exist = False

    for roll_no, student in students.items():
        issues = []
        if roll_no.strip() == "":
            issues.append("Empty Roll Number")

        name = student.get("name", "").strip()
        if name == "":
            issues.append("Empty Student Name")
        elif name.isdigit():
            issues.append("Name contains only digits")

        marks = student.get("marks", [])
        if len(marks) != len(SUBJECTS):
            issues.append(f"Incomplete subject marks (Expected {len(SUBJECTS)}, found {len(marks)})")
        else:
            for i, mark in enumerate(marks):
                if not (0 <= mark <= 100):
                    issues.append(f"Invalid marks in {SUBJECTS[i]} ({mark})")

        att = student.get("attendance", 0.0)
        if not (0 <= att <= 100):
            issues.append(f"Invalid Attendance ({att}%)")

        if issues:
            invalid_records_exist = True
            print(f"Roll No: {roll_no:10} | Name: {name:20} | Issues: {', '.join(issues)}")

    if not invalid_records_exist:
        print("All student records comply perfectly with validation schemas!")
    print("===========================================================")

# ------------------------------------------------------------
# FUNCTION 17: Export Student Results to a CSV File
# ------------------------------------------------------------
def export_to_csv():
    if len(students) == 0:
        print("\nNo student records available to export!")
        return

    import csv
    from google.colab import files

    filename = "student_results.csv"
    header = [
        "Roll Number",
        "Student Name",
        "Python Marks",
        "Mathematics Marks",
        "English Marks",
        "Physics Marks",
        "Data Analytics Marks",
        "Total Marks",
        "Average",
        "Grade",
        "Result"
    ]

    try:
        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(header)

            for roll_no, student in students.items():
                marks = student["marks"]
                total, average, _, _, grade, status = calculate_result(marks)
                
                row = [
                    roll_no,
                    student["name"],
                    marks[0], # Python
                    marks[1], # Mathematics
                    marks[2], # English
                    marks[3], # Physics
                    marks[4], # Data Analytics
                    total,
                    round(average, 2),
                    grade,
                    status
                ]
                writer.writerow(row)
        
        print(f"\nSuccessfully exported report to '{filename}'!")
        print("Downloading file now...")
        files.download(filename)

    except Exception as e:
        print(f"An error occurred while exporting the report: {e}")

# ------------------------------------------------------------
# MAIN PROGRAM: Menu-driven application
# ------------------------------------------------------------

def main():

    while True:

        print("\n")
        print("=======================================")
        print("       STUDENT GRADE CALCULATOR")
        print("=======================================")

        print("1. Add Student")
        print("2. Display Student Result")
        print("3. Display All Students")
        print("4. Class Performance Analysis")
        print("5. Find Class Topper")
        print("6. Delete Student")
        print("7. Update Student Marks")
        print("8. Subject-Wise Performance Analysis")
        print("9. Student Ranking System")
        print("10. Scholarship Eligibility")
        print("11. Re-Examination Management")
        print("12. Student Performance Comparison")
        print("13. Attendance Eligibility")
        print("14. Database Integrity Report")
        print("15. Export Student Report")
        print("16. Exit")

        print("=======================================")

        choice = input("Enter your choice (1-16): ")

        if choice == "1":

            add_student()

        elif choice == "2":

            display_student()

        elif choice == "3":

            display_all_students()

        elif choice == "4":

            class_analysis()

        elif choice == "5":

            find_topper()

        elif choice == "6":

            delete_student()

        elif choice == "7":

            update_marks()

        elif choice == "8":

            subject_analysis()

        elif choice == "9":

            student_ranking()

        elif choice == "10":

            scholarship_checker()

        elif choice == "11":

            re_examination()

        elif choice == "12":

            compare_students()

        elif choice == "13":

            attendance_eligibility()

        elif choice == "14":

            validate_data()

        elif choice == "15":

            export_to_csv()

        elif choice == "16":

            print("\nThank you for using Student Grade Calculator!")
            break

        else:

            print("\nInvalid choice! Please select between 1 and 16.")


# Start the application
main()
