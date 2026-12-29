

print("===== Python Basics =====")

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("My name is",name)
print("My age is",age)

number = 10
decimal = 10.5
text = "Python"
is_student = True

print(type(number))
print(type(decimal))
print(type(text))
print(type(is_student))

print("\n===== Logical Reasoning =====")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a>b:
    print("Largest number:",a)
else:
    print("Largest number:",b)


for i in range(1,11):
    print(i)


print("\n===== Data Literacy =====")

students = ["Kanishka","Tharun","Priya"]
marks = [90,80,70]

print("Student Names:",students)
print("Student Marks:",marks)
print("Total Students:",len(students))