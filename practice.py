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

# num = 30
# if num*2:
#     print("True")
# elif num==30:
#     print("num==30")
# else:
#     print("False")

num=int(input("Enter the number: "))
if num>0:
    print(f"{num} is positive")
elif num<0:
    print(f"{num} is nagitive")
else:
    print(f"{num} is zero")

if num%2==0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")
if num%3==0 and num%5==0:
    print(f"{num} is divisible by both 3 and 5.")
else:
    print(f"{num} is not divisible by both 3 and 5.")

if num%3==0 and num%5==0:
    print(f"{num} is divisible by both 3only or 5 only.")
elif num%3==0:
    print(f"{num} is divisible by 3 only")
elif num%5==0:
     print(f"{num} is divisible by 5 only")


if len(str(abs(num)))==2:
    print(f"{num} is two digit")
elif len(str(abs(num)))==3:
    print(f"{num} is three digit") 
else:
    print(f"{num} is other number")