def read_file(path):
    lines = []
    with open(path) as file:
        for line in file:
            line = line.strip('\n').split(',')
            lines.append(line)
            print(line)
    return lines

def main():
    path = "Algorithms-From-Scratch\\00-Introduction\\students.csv"
    students = read_file(path)
    passed_students = []
    failed_students = []
    total_averages = 0
    max_avg = -1
    best_student = ""
    
    for student in students:
        print(student)
        midterm = float(student[2])
        final = float(student[3])
        average = midterm * 0.4 + final * 0.6
        student.append(average)
        total_averages += average
        if average >= max_avg:
            max_avg = average
            best_student = student[1]
        if average >= 60:
            passed_students.append(student)
        else:
            failed_students.append(student)

    print(f"Passing students ({len(passed_students)}):")
    for passed in passed_students:
        print(f"{passed[0]}- {passed[1]} : {passed[4]:.2f}")
    
    print(f"Failing students ({len(failed_students)}):")
    for failed in failed_students:
        print(f"{failed[0]}- {failed[1]} : {failed[4]:.2f}")
    

    print("Class average: {:.2f}".format(total_averages / 20))
    print(f"Best Student: {best_student} | average: {max_avg}")

main()