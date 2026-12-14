# number=[10,20,30,40,50,60,70]
# total=0
# for i in number:
#     total=total+i
# print(total)

# number='123456789'
# total=0
# for i in number:
#     total=total+int(i)
# print(total)

# data=[10,20,30,"rahul",'ajay',40,50]
# total=0
# for i in data:
#     if type(i)==int:
#         total=total+i
# print(total)

# numbers=[10,11,12,13,14,15,16,17,18,19,20]
# total=0
# for i in numbers:
#     if i%2==0:
#         print(i)
#         total=total+i
# print(total)

employee={'niranjan':200000,'harshad':40000,'Pavan':35000,'Shahid':30000,'Omkar':67000,'Nikhil':20000}
# employe_name=[]
# salary=[]
# for i,j in employee.items():
#     employe_name.append(i)
#     # salary.append(j)

# print(employe_name)
# print(salary)

# low_salary=[]
# for i,j in employee.items():
#     if j<50000:
#         low_salary.append(i)
# print(low_salary)
    
empname=set()
salary=[]
for i,j in employee.items():
    empname.add(i)
    salary.append(j)
print(empname)
print(empname)