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


# x=[12,34,56,78]
# # add
# x.append(67)
# # access
# print(x[1])
# # delete
# x.remove(12)
# print(x)
# # update
# x.extend([33,55,66,77])
# print(x)

# z={22,34,56,78,34,56,76,12,90,76}
# # add
# z.add(100)
# print(z)
# # update
# z.update([12,33,45])
# print(z)
# #delete
# z.remove(22)

d={1:"Niranjan",'course':'Python','Duration':"5 months"}
# access
# print(d['course'])
get=d.get('Duration')
# update
z=d['Duration']="4 month"
d.update()

# remove
d.pop('course')
print(d)

# add
d['Fee']=3000
print(d)