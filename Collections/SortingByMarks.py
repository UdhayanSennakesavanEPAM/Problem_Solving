students = [
    ("Arun", 85),
    ("Fala", 92),
    ("Charan", 85),
    ("David", 95),
    ("Ezhil", 92)
]

for i in range(0, len(students)):
    for j in range(i+1, len(students)):
        student1 = students[i]
        student2 = students[j]
        if student1[1] < student2[1]:
            students[i] = student2
            students[j] = student1

        elif student1[1] == student2[1]:
             if student1[0] > student2[0]:
                 students[i], students[j] = student2, student1

print(students)