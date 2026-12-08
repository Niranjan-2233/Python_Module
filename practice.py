# Student age
# Marks (out of 100)
# Attendance percentage
# Whether the student has paid fees (yes or no)
'''
age=int(input("Enter your age: "))
if age>=18:
    print("Age Criteria Satisfied")
else :
    print("Age Criteria Not Satisfied")

marks=eval(input("Enter your marks: "))
if marks>=60:
    print("Marks Criteria Satisfied")
else :
    print("Marks Criteria Not Satisfied")

attendance=eval(input("Enter your Attendance percentage: "))
if attendance>=75:
    print("Attendance Criteria Satisfied")
else :
    print("Attendance Criteria Not Satisfied")

fees=input("Paid fees (yes or no): ")
if fees=="yes":
    print("Fees Paid")
else :
    print("Fees Not Paid")

if age >= 18 and marks >= 60 and attendance >= 75 and fees == "yes":
    print("Eligible for Admission")
else:
    print("Not Eligible for Admission")

'''


# multipal if 
# num=30
# if num==30:
#     print("true")
# if num*2:
#     print("True")
# if num*5:
#     print("True")

num = 30
if num*2:
    print("True")
elif num==30:
    print("num==30")
else:
    print("False")

