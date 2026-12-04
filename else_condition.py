# print("Start")
# num=int(input("Enter the number: "))
# if num>50:
#     print(f"{num} is greter then 50")
# else:
#     print(f"{num} is less than 50")
# print("Stop")

# num=int(input("Enter the number: "))
# if num%2:
#     print(f"{num} is odd")
# else:
#     print(f"{num} is even")

# WAP to check persont is eligible for voting
# age=int(input("Enter your age: "))
# if age>=18:
#     print("You are eligiable for voting")
# else:
#     print("You are not eligiable")


# WAP to check a pass of fail
# marks=int(input("Enter the marks: "))
# if marks>=28:
#     print(f"You are pass {marks}/70")
# else:
#     print(f"You are fail {marks}/70")


# WAP to saperate number 
# number=[10,-20,30,-40,50,-60,70,-80,90]
# n=[]
# p=[]
# for i in number:
#     if i<0:
#         n.append(i)
#     else:
#         p.append(i)
# print("Nagitive list",n)
# print("Positive list",p)

# write a program to cal bill amount after discount
amount=int(input("Enter the amount: "))
ten=amount-(amount*10/100)
five=amount-(amount*5/100)
if amount>5000:
    print(f"You got a 10% discount{ten}")
else:
    print(f"You got a 5% discount {five}")