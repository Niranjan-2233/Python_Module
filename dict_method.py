student_details={'roll no':12,'name':'nirajan','course':'Python','test marks':{'test1':67,'test2':87,'test3':76,'test4':89},}

# add value
# S=var[key]=value
# M=var.update(key=value)
# student_details['city']='nagar'
# student_details.update(age=21)


# Access data
# S=var[key]--> return value
# Ṃ=var.get(key)-->return value if the value of key not found return none
# print(student_details['name'])
# print(student_details.get("n"))

# Delete
# M=var.pop()
# M=var.popitem()-->delete random key and value
# print(student_details.pop("roll no"))
# print(student_details.popitem())
# print(student_details)


# Update
# S= var[key]=updatedvalue
# student_details['course']='AWS'
# print(student_details)

product={'p_id':101,'P_name':'laptop','MRP':50000,'category':'Electronic'}
# print(product)
# print(type(product))
'''
# add
product.update(discount=10)
print(product)
# access
print(product['category'])
print(product['MRP'])
# update
product['MRP']=60000
print(product)
# Delete
product.pop('p_id')
print(product)
'''

# product={'p_id':101,'P_name':'laptop','MRP':50000,'category':'Electronic'}
# print(product)

# student=['nirajan','harshad','shahid','nilesh']
# marks=dict.fromkeys(student,)
# print(marks)
product={'p_id':101,'P_name':'laptop','MRP':50000,'category':'Electronic'}
# for i in product.values():
#     print(i)
for i,j in product.items():
    print(i,j)