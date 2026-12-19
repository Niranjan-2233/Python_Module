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


# E_name=[]
# B_salary=[]
# Y_exp=[]
# Dept=[]
# Final_annual_salaries=[]
# fas=0
# user=int(input("How many employees are in the company: "))
# for information in range(user):
#     employee_name=input("Enter employee name: ")
#     E_name.append(employee_name)
#     Basic_salary=int(input("Enter Basic salary: "))
#     B_salary.append(Basic_salary)
#     Year_exp=int(input("Enter Year of experience: "))
#     Y_exp.append(Year_exp)
#     Department=input("Enter Department:")
#     Dept.append(Department)

#     # annual salary calculation
#     annual_salary=Basic_salary*12
#     print(f"Annal salary= {annual_salary}")

#     if Year_exp<2:
#         bonus=annual_salary*5/100
#     elif Year_exp>=2 and  Year_exp<5:
#         bonus=annual_salary*10/100
#     elif Year_exp>=5:
#         bonus=annual_salary*15/100

#     print(f"Bonus= {bonus} | final annual salary after adding the bonus= {annual_salary+bonus}")

#     avg=annual_salary+bonus
#     Final_annual_salaries.append(avg)
#     for a in Final_annual_salaries:
#         fas=fas+a
# avr=fas/user
# print(f"Average annualsalaries: {avr} ")

# high = B_salary[0]
# low = B_salary[0]

# high_index = 0
# low_index = 0
# for i in range(len(B_salary)):
#     if B_salary[i]>high:
#         high=B_salary[i]
#         high_index=i

#     if B_salary[i]<low:
#         low=B_salary[i]
#         low_index=i

# print(f"High Salary employ: {E_name[high_index]} | Salary: {high}Rs")
# print(f"Low Salary employ: {E_name[low_index]} | Salary: {low}Rs")
# print(f"Average Annual salary: {avg}")

# Earn_fifty=0
# for earn in B_salary:
#     if earn>50000:
#         Earn_fifty+=1
# print(f"employees earning more than ₹50,000 monthly: {Earn_fifty}")

# # Count employees in each department.
# unique_departments = ["IT", "HR", "Sales"]
# for u in unique_departments:
#     count=0
#     for d in Dept:
#         if u==d:
#             count=count+1
#     print(u,count)



'''
Write a Python program that:
1. Takes a student's name as input.
2. Takes their age as input.
3. Takes their percentage as input.
4. Stores all three values in separate variables.
5. Prints the values along with their data types using type().


name=input("Enter your name: ")
age=int(input("Enter your age: "))
per=float(input("Enter percentage: "))
print(type(name))   
print(type(age))   
print(type(per))   
'''

'''
Write a Python program that takes two numbers from the user and performs:
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Floor division
6. Modulus
7. Exponentiation

num1=int(input("Enter number 1: "))
num2=int(input("Enter number 2: "))
print(f"""
Addition: {num1+num2}
Subtraction: {num1-num2}
Multiplication: {num1*num2}
Division: {num1/num2}
Floor division: {num1//num2}
Modulus: {num1%num2}
Exponentiation: {num1**num2}
""")
'''

'''
Problem: Electricity Bill Calculator

Write a Python program that accepts electricity units consumed and calculates the bill using these slabs:
Units consumed	       Rate per unit
First 100 units	            ₹2
Next 100 units (101–200)	₹3
Next 100 units (201–300)	₹5
Above 300 units         	₹7
Example: If consumption is 250 units:
- First 100 × ₹2 = ₹200
- Next 100 × ₹3 = ₹300
- Next 50 × ₹5 = ₹250
- Total bill = ₹750
'''
# Electricity_bill=int(input("Accepts electricity units: "))
# total=0
# first_slab = 100 * 2
# second_slab = 100 * 3
# third_slab = 50 * 5
# total = first_slab + second_slab + third_slab

# if Electricity_bill<=100:
#     bill=Electricity_bill*2
#     total+=bill
# elif Electricity_bill>=101 and Electricity_bill<=200:
#     bill=Electricity_bill*3
#     total+=bill
# elif Electricity_bill>=201 and Electricity_bill<=300:
#     bill=Electricity_bill*5
#     total+=bill
# elif Electricity_bill>300:
#     bill=Electricity_bill*7
#     total+=bill

# print(f"Total bill= {total}")


'''
Write a Python program that accepts an integer from the user and performs these tasks:
1. Check whether the number is positive, negative or zero.
2. Check whether it is even or odd.
3. Check whether it is divisible by 3.
4. Check whether it is divisible by 5.
5. Check whether it is divisible by both 3 and 5.
6. Count the total number of digits.


user=int(input("Enter number: "))
if user==0:
    print("Number is zero")
elif user>0:
    print("Number is positive")
elif user<0:
    print("Number is negative")
if user%2==0:
    print("Number is even")
else:
    print("Number is odd")
if user%3==0 and user%5==0:
    print("divisible by both 3 and 5")
elif user%3==0:
    print("Divisible By 3")
elif user%5==0:
    print("Divisible by 5")

a=len(str(abs(user)))
print(f"total number of digits {a}") 
'''

'''
Write a program that checks password strength.

Requirements:

A password must satisfy five conditions:
1. At least 8 characters.
2. At least one uppercase letter.
3. At least one lowercase letter.
4. At least one digit.
5. At least one special character from @#$!%.
'''
# use=input("Enter your password: ")
# count=0
# uppercase=0
# lowercase=0
# digit=0
# special=0
# if len(use)>=8:
#     count=1
# for i in use:
#     if i.istitle():
#         uppercase=1
#     elif i.islower():
#         lowercase=1
#     elif i.isnumeric():
#         digit=1
#     elif i in "@#$!%":
#         special=1
    
# total=count+uppercase+lowercase+digit+special
# if total==5:
#     print("Strong")
# elif total>=3 and total<=4:
#     print("Moderate")
# elif total<3:
#     print("Weak")


customer=int(input("how many products do you wants to purchase: "))
pro_price=[]
for i in range(customer):
    product=int(input("Enter product price: "))
    pro_price.append(product)

total_price=0
high=pro_price[0]
lowest=pro_price[0]
for i in pro_price:
    total_price+=i
    if i>high:
        high=i
    elif i<lowest:
        lowest=i

avg=total_price/customer
a=[]
for i in pro_price:
    if i>avg:
        a.append(i)

count=0
for x in pro_price:
    if x>1000:
        count+=1

print(f'''
Total price= {total_price}
Highest price= {high}
lowest price= {lowest}
Avrage= {avg}
Product above avrage= {a}
More than 1000= {count}
''')




    
        


