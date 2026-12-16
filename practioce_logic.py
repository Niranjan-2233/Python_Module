# pass_marks=[]
# fail_marks=[]
# pass_name=[]
# student={'mayur':60,'niranjna':70,"priya":56,'Jay':60,'harshad':50}
# for std,mar in student.items():
#     if mar>35:
#         pass_marks.append(std)
#     else:
#         fail_marks.append(std)
      
# print(pass_marks)
# print(fail_marks)
    
# high_salary={}
# low_salary={}
# student={'mayur':60000,'niranjna':7000,"priya":56000,'Jay':60000,'harshad':50000}

# for name,sal in student.items():
#     if sal>=50000:
#         high_salary[name]=sal
#     else:
#         low_salary[name]=sal
# print(high_salary)
# print(low_salary)

# per={}
# student={'mayur':60000,'niranjna':7000,"priya":56000,'Jay':60000,'harshad':50000}

# for name,sal in student.items():
#         up=sal+sal*10/100
#         student[name]=up
# print(student)
    
# student={'mayur':60000,'niranjna':7000,"priya":56000,'Jay':60000,'harshad':50000}
# for name,sal in student.items():
#     if sal>=50000:
#         up=sal+sal*5
#         student[name]=up
#     else:
#         up=sal+sal*10
#         student[name]=up
# print(student)



# product={'Laptop':65000,'Mouse':800,'Keybord':1500,'Monitor':18000,'headphones':2500}
# expencive_product={}
# affortable_product={}
# for pro,price in product.items():
#     if price>=10000:
#         expencive_product[pro]=price
#     else:
#         affortable_product[pro]=price

# print(expencive_product)
# print(affortable_product)


# product={'Laptop':65000,'Mouse':800,'Keybord':1500,'Monitor':18000,'headphones':2500}

# for name,price in product.items():
#     up=price+price*10
#     product[name]=up
# print(product)



# product={'Laptop':65000,'Mouse':800,'Keybord':1500,'Monitor':18000,'printer':12000}
# for pro,pri in product.items():
#     if pri>=20000:
#         up=pri+pri*5/100
#         product[pro]=up
#     else:
#         up=pri+pri*12/100
#         product[pro]=up
# print(product)


# product={'Laptop':65000,'Mouse':800,'Keybord':1500,'Monitor':18000,'printer':12000}
# discounted_product={}

# for pro,pri in product.items():
#     if pri>=15000:
#         up=pri+pri*15/100
#         discounted_product[pro]=up
#     else:
#         up=pri+pri*5/100
#         discounted_product[pro]=up

# print(discounted_product)



# product={'Laptop':8,'Mouse':45,'Keybord':12,'Monitor':5,'USB Cable':60}
# low_stock={}
# medium_stock={}
# high_stock={}
# for pro,stock in product.items():
#     if stock<10:
#         low_stock[pro]=stock
#     elif stock>=10 and stock<=30:
#         medium_stock[pro]=stock
#     elif stock>30:
#         high_stock[pro]=stock
# print(low_stock)
# print(medium_stock)
# print(high_stock)

# product={'Laptop':65000,'Mouse':800,'Keybord':1500,'Monitor':18000}
# for pro,pri in product.items():
#     if pri<5000:
#         up=pri+pri*8/100
#         product[pro]=up
#     elif pri>=5000 and pri<=20000:
#          up=pri+pri*6/100
#          product[pro]=up
#     elif pri>20000:
#         up=pri+pri*4/100
#         product[pro]=up
# print(product)

'''
details={1:{'name':'Niranjan','course':'Data science','Duration':'5 months','Fees':20000},
2:{'name':'Harshad','course':'Data Analytic','Duration':'6 months','Fees':18000},

3:{'name':'Shahid','course':'AWS','Duration':'3 months','Fees':21000},
4:{'name':'Priya','course':'Python','Duration':'2 months','Fees':10000}
         }

employee={101:{'Name':'Niranjan','Department':'HR','Salary':70000,'Working hourse':8},
          102:{'Name':'Harshad','Department':'Devloper','Salary':50000,'Working hourse':7},
          103:{'Name':'Shahid','Department':'Devloper','Salary':60000,'Working hourse':9}}

# access nested dict
print(employee[102]['Name'])

# add in mested dict
employee[101]['City']='pune'
employee[101]['City']='Mumbai'
# print(employee[101])

# delete
employee[101].pop('Department')
print(employee[101])
'''
# employee={101:{'Name':'Niranjan','Department':'HR','Salary':70000,'Working hourse':8},
#           102:{'Name':'Harshad','Department':'Devloper','Salary':50000,'Working hourse':7},
#           103:{'Name':'Shahid','Department':'Devloper','Salary':60000,'Working hourse':9}}

# for i in employee:
    # print(i)
# for i in employee.items():
#     print(i)

# for i,dic in employee.items():
#     # if dic['Salary']>25000:
#     #     print(f" {i}: {dic['Salary']}")
#     if dic['Department']=='Devloper':
#         print(f"{dic['Name']} is in Devloper")




