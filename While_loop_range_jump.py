# n=range(1,10,1)
# for i in n:
#     print(i)

# for i in range(1,20,2):
#     print(i) # itrate from 1 to 19 step by 2

# # WAP to print numbers from 10 to 12
# # WAP numbers from 30 to 20
# # WAP to print even number to print from 1-20

# for i in range(10,21,1):
#     print(i)

# for i in range(30,21,1):
#     print(i)

# for i in range(1,21):
#     if i%2==0:
#         print(i)
# for i in range(1,21):
#     if i%3==0:
#         print(i)

# stud=int(input("Enter number of student: "))
# stu=[]
# for i in range(2):
#     name=input("Enter the name: ")
#     stu.append(name)
# print(stu)

# dictionary in range 
# std={}
# for i in range(3):
#     name=input("Enter name: ")
#     marks=int(input("Enter marks: "))
#     std[name]=marks
# print(std)

# student=[]
# add="yes"
# while add=="yes":
#     name=input("Enter the name:")
#     student.append(name)
#     add=input("Do you want to update: ")
# print(student)
    
'''while loop in python is a control flow statement that repately executes a block of code as long as a specified condition remains True'''
# student={}
# add="yes"
# while add=="yes":
#     name=input("Enter name: ")
#     marks=int(input("Enter marks: "))
#     student[name]=marks
#     add=input("Do you want to add: ")
# print(student)

student={}
id=101
while id<=103:
    name=input("Enter name: ")
    course=input("Enter course: ")
    student[id]={"name":name,"course":course}
    id+=1
print(student)

'''
number of iteration unknown-->while loop
var=value
while condition:
# code
update_condition

control_flow:
brek,continue,pass
'''