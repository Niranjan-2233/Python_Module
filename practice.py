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


# num=int(input("Enter the number: "))
# if num>0:
#     print(f"{num} is positive")
# elif num<0:
#     print(f"{num} is nagitive")
# else:
#     print(f"{num} is zero")

# if num%2==0:
#     print(f"{num} is even")
# else:
#     print(f"{num} is odd")
# if num%3==0 and num%5==0:
#     print(f"{num} is divisible by both 3 and 5.")
# else:
#     print(f"{num} is not divisible by both 3 and 5.")

# if num%3==0 and num%5==0:
#     print(f"{num} is divisible by both 3only or 5 only.")
# elif num%3==0:
#     print(f"{num} is divisible by 3 only")
# elif num%5==0:
#      print(f"{num} is divisible by 5 only")


# if len(str(abs(num)))==2:
#     print(f"{num} is two digit")
# elif len(str(abs(num)))==3:
#     print(f"{num} is three digit") 
# else:
#     print(f"{num} is other number")


# password=input("Enter Password: ")
# length=0
# upper=0
# lower=0
# digit=0
# special=0
# count=0
# if len(password)>=8:
#     length=1
# for i in password:
#     if i.isupper():
#         upper=1
#     elif i.islower():
#         lower=1
#     elif i.isdigit():
#         digit=1
#     elif i in "!@#$%&*":
#         special=1

# count=length+upper+lower+digit+special

# if count==5:
#     print("Strong")
# elif count >= 3:
#     print("Moderate")
# else:
#     print("Weak")


# prices=[]
# product=int(input("Enter number of products: "))
# for i in range(product):
#     price=int(input(f"Enter product price {i+1}: "))
#     prices.append(price)
# total=sum(prices)
# print(f"total bill: {total}",)

# if total<1000:
#     dic=total*0/100
#     print("No discount")
# elif total>=1000 and total<=4999:
#     dic=total*5/100
#     print(f"you get flash {dic} off")
# elif total>=5000 and total<=9999:
#     dic=total*10/100
#     print(f"you get flash {dic} off")
# elif total>=10000:
#     dic=total*15/100
#     print(f"you get flash {dic} off")
# if total>=5000:
#     print("Free delivery")
#     a=total+0
# elif total<5000:
#     print("delivery charges 100Rs")
#     a=total+100
# final_bill=a-dic
# print(f"Final amount to pay: {final_bill}")



# string="nirajan"
# non=''
# for i in string:
#     if 'a'<=i<='z':
#         upp=chr(ord(i)-32)
#         non+=upp
#     else:
#         non+=i
# print(non)



# prices=[]
# product=int(input("Enter number of products: "))
# for i in range(product):
#     price=int(input(f"Enter product price {i+1}: "))
#     prices.append(price)
# print(prices)

# high=prices[0]
# low=prices[0]
# avg=0
# above_avg=[]
# thousand=[]
# for x in prices:
#     if x>high:
#         high=x
#     elif x<low:
#         low=x
# total=sum(prices)
# a=total/len(prices)
# avg=a
# for y in prices:
#     if y>avg:
#         above_avg.append(y)
#     if y>1000:
#         thousand.append(y)           
# print(f"highest price: {high}")
# print(f"lowest price: {low}")
# print(f"avrage price:{avg}")
# print(f"above avrage list: {above_avg}")
# print(f"Products above ₹1000: {len(thousand)}")



# Stud_name=[]
# Total_marks=[]
# Percentages=[]
# grades = []
# results = []
# user=int(input("How much student are in class: "))
# for i in range(user):
#     Student_name=input("Enter student name: ")
#     Stud_name.append(Student_name)
#     Python_marks=float(input("Enter python marks: "))
#     SQL_marks=float(input("Enter SQL marks: "))
#     PowerBI_marks=float(input("Enter Power BI marks: "))

#     # Calculate each student's total marks and percentage.
#     total_marks=Python_marks+SQL_marks+PowerBI_marks
#     Total_marks.append(total_marks)
#     percentage=(total_marks/300)*100
#     Percentages.append(percentage)
#     print(f'''
# Total marks: {total_marks}
# Percentage: {percentage:.2f}%
# ''')

#     if Python_marks>=35 and  SQL_marks>=35 and PowerBI_marks>=35 and percentage>=90 :
#         print("Grade: A+")
#         grades.append('A+')
#         results.append('Pass')
#     elif Python_marks>=35 and  SQL_marks>=35 and PowerBI_marks>=35 and percentage>=80 :
#         print("Grade: A")
#         grades.append('A')
#         results.append('Pass')
#     elif Python_marks>=35 and  SQL_marks>=35 and PowerBI_marks>=35 and percentage>=70 :
#         print("Grade: B")
#         grades.append('B')
#         results.append('Pass')
#     elif Python_marks>=35 and  SQL_marks>=35 and PowerBI_marks>=35 and percentage>=60:
#         print("Grade: C")
#         grades.append('C')
#         results.append('Pass')
#     elif Python_marks<35 or  SQL_marks<35 or PowerBI_marks<35 or  percentage<60:
#         print("Grade: Fail")
#         grades.append('Fail')
#         results.append('Fail')
#     print('-'*70)
# pass_std=0
# fail_std=0
# for p in results:
#     if p=='Pass':
#         pass_std=pass_std+1
#     else:
#         fail_std=fail_std+1

# print(f'''
# Pass student: {pass_std}
# Fail student: {fail_std}
# ''')
# class_avg=sum(Percentages)/user
# print(f"Class average is: {class_avg:.2f}")

# high = Percentages[0]
# low = Percentages[0]

# high_index = 0
# low_index = 0

# for i in range(len(Percentages)):
#     if Percentages[i] > high:
#         high = Percentages[i]
#         high_index = i

#     if Percentages[i] < low:
#         low = Percentages[i]
#         low_index = i

# print(f"Highest-scoring student: {Stud_name[high_index]} - {high}%")
# print(f"Lowest-scoring student: {Stud_name[low_index]} - {low}%")


E_name=[]
B_salary=[]
Y_exp=[]
Dept=[]
Final_annual_salaries=[]
fas=0
user=int(input("How many employees are in the company: "))
for information in range(user):
    employee_name=input("Enter employee name: ")
    E_name.append(employee_name)
    Basic_salary=int(input("Enter Basic salary: "))
    B_salary.append(Basic_salary)
    Year_exp=int(input("Enter Year of experience: "))
    Y_exp.append(Year_exp)
    Department=input("Enter Department:")
    Dept.append(Department)

    # annual salary calculation
    annual_salary=Basic_salary*12
    print(f"Annal salary= {annual_salary}")

    if Year_exp<2:
        bonus=annual_salary*5/100
    elif Year_exp>=2 and  Year_exp<5:
        bonus=annual_salary*10/100
    elif Year_exp>=5:
        bonus=annual_salary*15/100

    print(f"Bonus= {bonus} | final annual salary after adding the bonus= {annual_salary+bonus}")

    avg=annual_salary+bonus
    Final_annual_salaries.append(avg)
    for a in Final_annual_salaries:
        fas=fas+a
avr=fas/user
print(f"Average annualsalaries: {avr} ")

high = B_salary[0]
low = B_salary[0]

high_index = 0
low_index = 0
for i in range(len(B_salary)):
    if B_salary[i]>high:
        high=B_salary[i]
        high_index=i

    if B_salary[i]<low:
        low=B_salary[i]
        low_index=i

print(f"High Salary employ: {E_name[high_index]} | Salary: {high}Rs")
print(f"Low Salary employ: {E_name[low_index]} | Salary: {low}Rs")
print(f"Average Annual salary: {avg}")

Earn_fifty=0
for earn in B_salary:
    if earn>50000:
        Earn_fifty+=1
print(f"employees earning more than ₹50,000 monthly: {Earn_fifty}")

# Count employees in each department.
unique_departments = ["IT", "HR", "Sales"]
for u in unique_departments:
    count=0
    for d in Dept:
        if u==d:
            count=count+1
    print(u,count)

   