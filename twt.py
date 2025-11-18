n = int(input("Enter the number of students: "))
data={}
for _ in range(n):
    name = input("Enter name: ")
    marks = float(input("Enter percentage marks: "))
    data[name] = marks
print(data.items())
