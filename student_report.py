FILENAME = "student_report.txt"

students = []
while True:
    name = input("Enter student name (q to quit): ")
    if name.lower() == 'q':
        break

    score = input("Enter score: ")

    if name.isalpha() and len(name) >=3 and score.isdigit():
        students.append({"name":name,"score":int(score)})
    else:
        print("Invalid input(s)!")

if not students:
    print("students data is empty!")
else:
    print("STUDENTS REPORT\n")
    print("---------------\n")
    for s in students:
        status = "PASS" if s["score"] > 50 else "FAIL" 
        print(f"{s["name"]} -> {s["score"]} : Status -> {status}\n")
    print("Average Score\n")
    print("-------------\n")
    Avg_score = sum(s["score"] for s in students)/len(students)
    print("Avg. score is ",Avg_score)

    print("Best Student\n")
    print("-------------\n")
    best_student = max(students, key=lambda x:x["score"])     
    print(f"best student is {best_student["name"]} with score: {best_student["score"]}")

    #write report to a file
           
    with open(FILENAME, 'w') as file:
        file.write("STUDENTS REPORT\n---------------\n")
        for s in students:
            status = "PASS" if s["score"] > 50 else "FAIL"
            file.write(f"{s["name"]} -> {s["score"]}: status -> {status}\n")
        
        file.write(f"Average score: {Avg_score}\n")
        file.write(f"Best student: {best_student["name"]}, with score: {best_student["score"]}")
    print(f"Report written to {FILENAME}\n")



        
        

        