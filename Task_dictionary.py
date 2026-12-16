number=[10,20,30,40,50,60,70]
total=0
for i in number:
    total=total+i
print(total)

number='123456789'
total=0
for i in number:
    total=total+int(i)
print(total)

data=[10,20,30,"rahul",'ajay',40,50]
total=0
for i in data:
    if type(i)==int:
        total=total+i
print(total)

numbers=[10,11,12,13,14,15,16,17,18,19,20]
total=0
for i in numbers:
    if i%2==0:
        print(i)
        total=total+i
print(total)

employee={'niranjan':200000,'harshad':40000,'Pavan':35000,'Shahid':30000,'Omkar':67000,'Nikhil':20000}
employe_name=[]
salary=[]
for i,j in employee.items():
    employe_name.append(i)
    # salary.append(j)

print(employe_name)
print(salary)

low_salary=[]
for i,j in employee.items():
    if j<50000:
        low_salary.append(i)
print(low_salary)
    
empname=set()
salary=[]
for i,j in employee.items():
    empname.add(i)
    salary.append(j)
print(empname)
print(empname)


products = {
    101: {"pname": "Laptop", "category": "Electronics", "brand": "HP", "mrp": 55000},
    102: {"pname": "Mobile", "category": "Electronics", "brand": "Samsung", "mrp": 25000},
    103: {"pname": "Headphones", "category": "Electronics", "brand": "Boat", "mrp": 1500},
    104: {"pname": "Office Chair", "category": "Furniture", "brand": "Godrej", "mrp": 8500},
    105: {"pname": "Table", "category": "Furniture", "brand": "Ikea", "mrp": 12000},
    106: {"pname": "Shoes", "category": "Footwear", "brand": "Nike", "mrp": 4500},
    107: {"pname": "Smart Watch", "category": "Electronics", "brand": "Noise", "mrp": 3000},
    108: {"pname": "Backpack", "category": "Accessories", "brand": "Wildcraft", "mrp": 1800},
    109: {"pname": "Television", "category": "Electronics", "brand": "Sony", "mrp": 42000},
    110: {"pname": "Mixer Grinder", "category": "Home Appliances", "brand": "Prestige", "mrp": 3500}
}

# Print the names of all products.
for id,detail in products.items():
    print(detail["pname"])
    # Print the product ID and name of every product.
    print(f"{id} : {detail["pname"]}")
    #  Print all products belonging to the Electronics category.
    if detail['category']=="Electronics":
        print(f'{detail["pname"]} category {detail['category']}')
    #  Print all products whose MRP is greater than â‚¹5,000.
    if detail["mrp"]>5000:
        print(f"{detail["pname"]} MRP is greater than 5,000.")
    # Print all products whose MRP is less than â‚¹3,000.
    if detail["mrp"]<3000:
        print(f"{detail["pname"]} MRP is less than 3,000.")
    # Print all products manufactured by the brand Samsung.
    if detail["brand"]=="Samsung":
        print(f"{detail["pname"]} manufactured by the brand Samsung.")
    #  Print the names and MRP of all products belonging to the Furniture category.
    if detail["category"]=="Furniture":
        print(f"{detail["pname"]} MRP: {detail['mrp']} products belonging to the Furniture category.")


    # Print all products whose category is Electronics and MRP is greater than â‚¹10,000.
for id,detail in products.items():
    if  detail["category"]=="Electronics" and detail['mrp']>10000:
        print(f"{detail["pname"]}  category is Electronics and MRP is greater than10,000.")

ccount=0
# Count the total number of products in the dictionary.
for id,detail in products.items():
    if id:
        ccount+=1
print(f" total number of products in the dictionary: {ccount}")

# Count how many products belong to the Electronics category.
count=0 
for id,detail in products.items():
    if  detail["category"]=="Electronics":
        count+=1
print(f" products belong to the Electronics category: {count}")

# Count how many products have an MRP greater than â‚¹5,000.
count=0
for id,detail in products.items():
    if detail['mrp']>5000:
        count+=1
print(f" products have an MRP greater than 5,000.: {count}")       

# Count how many products belong to the Furniture category.
count=0
for id,detail in products.items():
    if detail["category"]=="Furniture":
        count+=1
print(f"products belong to the Furniture category : {count}") 

# 3. Count how many products are manufactured by the brand Boat
count=0
for id,detail in products.items():
    if detail['brand']=='Boat':
        count+=1
print(f"products are manufactured by the brand Boat : {count}")

# Count how many products have an MRP between 2,000 and 10,000.
count=0
for id,detail in products.items(): 
    if detail['mrp']>2000 and detail['mrp']<10000:
        count+=1
print(f"products have an MRP between 2,000 and 10,000 : {count}")

# Calculate the total MRP of all products
ttotal=0
for id,detail in products.items(): 
    ttotal=ttotal+detail['mrp']
print(f" total MRP of all products : {ttotal}")

# Calculate the total MRP of all Electronics products.
e_total=0
for id,detail in products.items(): 
    if detail['category']=='Electronics':
        e_total=e_total+detail['mrp']
print(f"total MRP of all Electronics products : {e_total}")

# Calculate the total MRP of all Furniture products.
total=0
for id,detail in products.items(): 
     if detail['category']=='Furniture':
         total=total+detail['mrp']
print(f" total MRP of all Furniture products : {total}")

#  Calculate the average MRP of all products

c=0
for id,detail in products.items(): 
    avg=ttotal/ccount
    c+=avg
print(f"average MRP of all products : {c}")

# Calculate the average MRP of Electronics products only.
avg_e=0
for id,detail in products.items(): 
    if detail['category']=='Electronics':
        e_avg=e_total/ccount
        avg_e+=e_avg
print(f"average MRP of Electronics products : {c}")

# Calculate the total MRP of products manufactured by Samsung and Sony.
samsung_sony=0
for id,detail in products.items():
    if detail['brand']=='Samsung' and detail['brand']=='Sony':
        samsung=samsung+detail['mrp']
print(f"total MRP of products manufactured by Samsung and Sony : {samsung_sony}")

# Calculate the total MRP of products whose MRP is greater than 10,000.
mrp=0
for id,detail in products.items():
    if detail['mrp']>10000:
        mrp+=detail['mrp']
print(f"total MRP of products whose MRP is greater than 10,000 : {mrp}")

# Calculate the total MRP of products whose category is Electronics and brand is Samsung.
Ele_sam=0
for id,detail in products.items():
    if detail['category']=='Electronics' and detail['brand']=='Samsung':
        Ele_sam+=detail['mrp']
print(f"total MRP of products whose category is Electronics and brand is Samsung : {Ele_sam}")

    


