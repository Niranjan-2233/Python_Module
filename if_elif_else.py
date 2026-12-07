# print("start")
# num=int(input("Enter the number: "))
# if num>0:
#     print(f"{num} is positive")
# elif num<0:
#     print(f"{num} is negitive")
# else:
#     print(f"{num} is zero")

# WAP to give a gread according to marks
# marks=eval(input("Enter Marks: "))
# if marks>=90:
#     print("Grade A+")
# elif marks>=80:
#     print("Grade A")
# elif marks>=70:
#     print("Grade B+")
# elif marks>=60:
#     print("Grade B")
# else:
#     print("Grade C")

# num=int(input("Enter the number: "))
# if num%3==0 and num%5==0:
#     print("divisible by 3 and divisible by 5")
# elif num%3==0:
#     print("divisible by 3")
# elif num%5==0:
#     print("divisible by 5")
# elif num%3==0 and num%5==0:
#     print("divisible by 3 and divisible by 5")
# else:
#     print("number is not divisiable by 3 & 5")

# data=[10,20,30,6.7,8.9,90,4.5,"raj","pavan",7.1,88,"python"]
# string=[]
# number=[]
# dot=[]
# for i in data:
#     if type(i)==int:
#         number.append(i)
#     elif type(i)==float:
#         dot.append(i)
#     else:
#         string.append(i)

# print(number)
# print(string)
# print(dot)


number=[11,22,33,[1,2,3],44,55,[4,5,6],[7,8],6]
x=[]
for num in number:
    if type(num)==list:
        for i in num:
            x.append(i)
    else:
         x.append(num)          
print(x)
   

# data="kunal@1234-raut#768"
# number=[]
# char=[]
# string=[]
# for x in data:
#     if x.isalpha():
#         string.append(x)
#     elif x.isdigit():
#         number.append(x)
#     else:
#         char.append(x)
# print(string)
# print(char)
# print(number)