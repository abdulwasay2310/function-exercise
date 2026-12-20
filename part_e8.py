students = [("Ali", 72), ("Sara", 91), ("Hamza", 65)]
sorted_students = sorted(students, key=lambda student: student[1], reverse=True)

print(sorted_students)  
