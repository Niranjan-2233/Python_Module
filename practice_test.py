# num=[0,-2,-4,5,6,7-8]
# positive=0
# nagetive=0
# zero=0
# for i in num:
#     if i>0:
#         positive=positive+1
#     elif i<0:
#         nagetive=nagetive+1
#     else:
#         zero=zero+1
    
# print(positive)
# print(nagetive)
# print(zero)


# marks=[76,87,56,34,98,78,67,84,36,97]
# P_count=0
# f_cont=0
# for i in marks:
#     if i>=75:
#         print(f"{i}Distinction")
#     elif i>=60:
#         print(f"{i}First Class")
#     elif i>=40:
#         print(f"{i}Pass")
#     else:
#         print(f"{i}Fail")
#     if i>=40:
#         P_count=P_count+1
#     else:
#         f_cont=f_cont+1

# print(P_count)
# print(f_cont)

        
# price=[450, 1200, 750, 2000, 300]
# total=0
# for i in price:
#     total=total+i
# print(total)
# if total>=5000:
#     dic=total*20/100
# elif total>=3000:
#     dic=total*10/100
# else:
#     dic=0
# final=total-dic

# print(f"total bill= {total} \ndiscount= {dic} \nfinal bill={final} ")

    
# x=[12, 15, 20, 25, 30, 36, 40, 45, 50, 60]
# a=0
# b=0
# c=0
# for i in x:
#     if i%3==0 and i%5==0:
#         print(f"{i} Divisible only by 3 & 5")
#     elif i%3==0:
#         print(f"{i} Divisible only by 3")
#     else:
#         print(f"{i} Not divisible by either 3 or 5")

# if i%3==0 and i%5==0:
#     a=a+1
# elif i%3==0:
#     b=b+1
# else:
#     c=c+1
# print(f"{a} Divisible only by 3 & 5 \n{b} Divisible only by 3 \n{c} Not divisible by either 3 or 5")

# salary=[18000, 25000, 45000, 32000, 15000, 60000, 28000]
# a=0
# b=0
# c=0
# for i in salary:
#     if i<20000:
#         print(f"{i} low salary")
#     elif i>=20000 and i<=40000:
#         print(f"{i} Medium Salary")
#     else:
#         print(f"{i} High salary")
#     if i<20000:
#         a=a+1
#     elif i>=20000 and i<=40000:
#         b=b+1
#     else:
#         c=c+1
# print(f'''
# Salary below ₹20,000:{a}
# Salary from ₹20,000 to ₹40,000 inclusive: {b}
# Salary above ₹40,000:{c}''')
    
# word=["Python", "AI", "Programming", "Data", "Loop", "Conditional", "Code"]
# it=0
# gt=0

# for i in word:
#     if len(i)<4:
#         print(f"{i} short word") 
#     if len(i)<7:
#         print(f"{i} Medium Word")
#     else:
#         print(f"{i} Long Word")
#     if i.istitle():
#         it=it+1
#     if len(i)>5:
#         gt=gt+1

# print(f'''
# words start with an uppercase letter= {it}
# more than five characters= {gt}''')


# product=[199.50, 550.00, 1200.75, 80.00, 2500.00, 750.50]
# print(product)
# for i in product:
#     if i>=2000:
#         dic=i*25/100
#     elif i>=1000:
#         dic=i*15/100
#     elif i>=500:
#         dic=i*10/100
#     else:
#         dic=i*5/100
#     final=i-dic
#     print(f'''
#     original prince {i}
#     dicount amount {dic}
#     final price {final}''')


# integers=[11, 24, 37, 40, 52, 63, 76, 89, 90, 101]
# even=0
# odd=0
# e_sum=0
# o_sum=0
# largest=0
# smaller=integers[0]
# for i in integers:
#     if i%2==0:
#         print(f"{i} is even number")
#         even=even+1
#         e_sum=e_sum+i
#     if i>largest:
#         largest=i
#     elif i<smaller:
#         smaller=i
        
# print("Odd numbers")
# for i in integers:
#     if i%2==1:
#         print(f"{i} is odd number")
#         odd=odd+1
#         o_sum=o_sum+i
    
# print(f"""
# count of {even}
# count of {odd}
# sum of even number: {e_sum}
# sum of even number: {o_sum}
# largest number: {largest}
# smaller number: {smaller}
# """)


# password=["Python123", "abc", "HELLO2026", "Data@123", "123456", "LearnPython"]
# moderate=0
# for i in password:
#     if len(i)<6:
#         print(f"{i} weak password")
#     elif  i.isdigit() or i.isalpha():
#         print(f"{i} Moderate")
#     elif  i.isalnum() and any(i):
#         print(f"{i} Strong")
    

records=[1200, 2500, 800, 4500, 3200, 1500, 5000, 900, 3800, 2100]
total=0
avg_daily=records[0]
low=records[0]
for i in records:
    if i<1500:
        print(f"{i} Low Performance")
    elif i>1500 and i<3000:
        print(f"{i} Average Performance")
    else:
        print(f"{i} good performance")
    total=total+i
    a=i/len(records)
    avg_daily=avg_daily+a
    if i<low:
        low=i


print(f"""
total sales: {total}
average daily sale: {avg_daily}
low sale: {low}""")