#lambda
c = lambda a, b : a * b
print(c(2, 3))

#labda function
def calculate(n):
    return lambda a : a * n
func = calculate(4)
print(func(5))

#lamba in build functions
nums = [13, 2, 3, 4, 5]
double = list(map(lambda a : a*2 , nums))
print(double)

filtered_nums = list(filter(lambda a : a%2 != 0, nums))
print(filtered_nums)

sorted_nums = sorted(nums)
print(sorted_nums)

students = {("Emil", 25), ("Tobias", 22), ("Linus", 28)}
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)

students = [("Udhayan", 21), ("Siddharth", 22), ("Methun", 19)]
sorted_student = sorted(students, key = lambda a : a[1])
print(sorted_student)

sorted_nums = sorted(nums, key = lambda x : x)
print(sorted_nums)
