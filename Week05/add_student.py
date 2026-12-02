students= []
for number in range(1,4):
    student_name = input(f"Enter name of student {students}:")
    students.append(student_name)
print()
print("Registered Students:")
for name in students:
    print(name)
print(len(students))
    
