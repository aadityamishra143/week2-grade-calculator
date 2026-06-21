
# Student Grade Calculator
# Week 2 Project - Control Flow & Data Structures
# Author: Aaditya Kumar

def calculate_grade(avg):
    if avg >= 90:
        return "A", "Excellent! Keep up the great work!"
    elif avg >= 80:
        return "B", "Very Good! You're doing well."
    elif avg >= 70:
        return "C", "Good. Room for improvement."
    elif avg >= 60:
        return "D", "Needs Improvement. Please study more."
    else:
        return "F", "Failed. Please seek help from teacher."

def get_valid_marks(subject):
    while True:
        try:
            marks = float(input(f"{subject}: "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input.")

def save_results(results):
    with open("saved_results.txt","w") as f:
        for r in results:
            f.write(str(r)+"\n")

def main():
    results = []
    while True:
        print("\n1. Enter Students")
        print("2. Search Student")
        print("3. Save Results")
        print("4. Exit")

        choice = input("Choice: ")

        if choice == "1":
            n = int(input("Number of students: "))
            for i in range(n):
                name = input("Name: ")
                m1 = get_valid_marks("Math")
                m2 = get_valid_marks("Science")
                m3 = get_valid_marks("English")

                avg = (m1+m2+m3)/3
                grade, comment = calculate_grade(avg)

                results.append({
                    "name": name,
                    "average": round(avg,1),
                    "grade": grade,
                    "comment": comment
                })

            print("\nRESULTS")
            for r in results:
                print(r)

            if results:
                avgs = [x["average"] for x in results]
                print("Class Average:", round(sum(avgs)/len(avgs),1))
                print("Highest:", max(avgs))
                print("Lowest:", min(avgs))

        elif choice == "2":
            name = input("Enter student name: ")
            found = False
            for r in results:
                if r["name"].lower() == name.lower():
                    print(r)
                    found = True
            if not found:
                print("Student not found")

        elif choice == "3":
            save_results(results)
            print("Results saved.")

        elif choice == "4":
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
