'''
Q1. Student Management and Result Analysis System
Create a dictionary containing information about 5 students.

Store the following details for each student:
- Roll Number
- Student Name
- Python Marks
- SQL Marks
- Power BI Marks
Example structure:
students = {
    101: {
        "name": "Amit",
        "python": 85,
        "sql": 78,
        "powerbi": 92
    },
    102: {
        "name": "Priya",
        "python": 65,
        "sql": 72,
        "powerbi": 68
    }
}
Tasks:
1. Display the total marks, percentage, and grade of every student.
2. Display students who scored at least 75% overall.
3. Display students who failed in any subject, assuming 35 marks is the passing score.
4. Find the student with the highest overall percentage.
5. Display the number of students in each grade category.
Grade Criteria:
- 90% and above: A+
- 80% to below 90%: A
- 70% to below 80%: B
- 60% to below 70%: C
- 35% to below 60%: D
- Below 35%: Fail


information={101:{"name": "Amit","python": 85,"sql": 78,"powerbi": 92},102:{"name": "Priya","python": 3,"sql": 72,"powerbi": 68},103:{"name": "Harshad","python": 85,"sql": 52,"powerbi": 61},104:{"name": "Shahid","python": 76,"sql": 57,"powerbi": 81},105:{"name": "Niranjan","python": 67,"sql": 81,"powerbi": 95}}
high=0
for i,j in information.items():
    print(f"""
roll number: {i} 
name: {j['name']} 
python: {j['python']} 
SQL: {j['sql']} 
Powerbi: {j['powerbi']}""")
    
    total=j['sql']+j['python']+j['powerbi']
    print(f"Total marks: {total}")
    
    per=(total/300)*100
    print(f"percantage: {per:.2f}")

    if j['python']<35: 
     print("Fail in python")
    elif j['sql']<35:
     print('Fail in SQL')
    elif j['powerbi']<35:
     print('Fail in powerBI')


    if per>= 90:
      print("Grade: A+")
    elif per>=80:
      print("Grade: A")
    elif per>=70:
      print("Grade: B")
    elif per>=60:
      print("Grade: C")
    elif per>=35:
      print("Grade: D")
    else:
      print("Fail")

    if per>=75:
        print(f"{j["name"]} who scored at least 75% overall")
    print("--------------------------------------------------")
if per>high:
  high+=per

print(f"{j["name"]} with the highest overall percentage")

'''
    


'''
Q2. Product Inventory Management System
Create a dictionary to store at least 8 products.

Store:
- Product ID
- Product Name
- Category
- Price
- Available Stock
Tasks:
1. Display all products with their total inventory value.
   Inventory Value = Price Ã— Available Stock
2. Display products with stock below 10 units.
3. Display products whose price is greater than â‚¹5,000.
4. Calculate the total inventory value of each category.
5. Display the most valuable product based on its inventory value.
Additional Condition:
If a product has zero stock, display "Out of Stock". If stock is below 5, display "Critical Stock".

product={1:{'Product Name':'laptop','Category':'Electronic','Price':50000,'Available Stock':7},2:{'Product Name':'T-shirt','Category':'Cloth','Price':500,'Available Stock':34},3:{'Product Name':'Chocolate','Category':'food','Price':40,'Available Stock':50},4:{'Product Name':'Light','Category':'Electronic','Price':100,'Available Stock':40},5:{'Product Name':'Mouse','Category':'Electronic','Price':300,'Available Stock':25},6:{'Product Name':'Milk','Category':'food','Price':50,'Available Stock':41},7:{'Product Name':'Drink','Category':'food','Price':20,'Available Stock':80},8:{'Product Name':'Cap','Category':'Cloth','Price':150,'Available Stock':35}} 

high=[]
h=0
for i,j in product.items():
    inventory_value=j['Price']*j['Available Stock']
    high.append(inventory_value)
   
    print(f"""
Product: {j['Product Name']}
Price: {j['Price']}
Available Stock: {j['Available Stock']}
Inventory value: {inventory_value}""")

    if j['Available Stock']<10:
        print(f"{j['Product Name'] }  stock below 10 units")

    if j['Price']>15000:
        print(f"{j['Product Name']} price is greater than 15,000")

# for num in high:
#     if num>h:
#         h=h+num
    # print(f"the most valuable product {h}")
    

    #CHAT GPT logic
    category_total = {}
for i, j in product.items():
    category = j['Category']
    inventory_value = j['Price'] * j['Available Stock']

    if category in category_total:
        category_total[category] += inventory_value

    else:
        category_total[category] = inventory_value


for category, total in category_total.items():
    print(f"{category}: ₹{total}")

product_name={}
for i,j in product.items():
    products=j['Product Name']
    inventory_value = j['Price'] * j['Available Stock']

    if products in product_name:
        product_name[products]+=inventory_value
    else:
        product_name[products]=inventory_value

   


for products, inv in product_name.items():
    if inv>h:
     h=h+inv
if inv>=h:
    print(f"most valuable {products} based on its inventory value")
'''

'''
Q3. Employee Payroll Management System
Create a dictionary containing details of at least 6 employees.

Store:
- Employee ID
- Employee Name
- Department
- Basic Salary
- Attendance Percentage
Calculate the salary using these rules:
- HRA = 20% of Basic Salary
- DA = 10% of Basic Salary
- PF = 12% of Basic Salary
- If attendance is below 75%, deduct an additional 10% of Basic Salary.
- Otherwise, no additional attendance deduction applies.
Net Salary = Basic Salary + HRA + DA - PF - Attendance Deduction
Tasks:
1. Calculate the net salary of every employee.
2. Display employees whose net salary exceeds â‚¹40,000.
3. Display employees with attendance below 75%.
4. Calculate the total salary expenditure for each department.
5. Find the employee receiving the highest net salary.


employee={1:{'Employee Name':'Niranjan','Department':'HR','Basic Salary':150000,' Attendance Percentage':80},2:{'Employee Name':'Amit','Department':'Service','Basic Salary':130000,' Attendance Percentage':70},3:{'Employee Name':'Harshad','Department':'Software dev','Basic Salary':80000,' Attendance Percentage':91},4:{'Employee Name':'Shubham','Department':'HR','Basic Salary':60000,' Attendance Percentage':65},5:{'Employee Name':'Nikhil','Department':'Fainance','Basic Salary':45000,' Attendance Percentage':95},6:{'Employee Name':'Shahid','Department':'Testing','Basic Salary':35000,' Attendance Percentage':60}}


for e_id,details in employee.items():
    hra=details['Basic Salary']*20/100
    da=details['Basic Salary']*10/100
    pf=details['Basic Salary']*12/100
    hand_on=details['Basic Salary']-hra-da-pf

    print(f"""
Basic salary= {details['Basic Salary']}
HRA= {hra}
DA= {da}
PF= {pf}
Total salary= {hand_on}
""")

# If attendance is below 75%, deduct an additional 10% of Basic Salary.
    deduct=details['Basic Salary']*10/100
    if details[' Attendance Percentage']<75:
        print(f"Your attendance is below 75%,we are deduct an additional 10% of Basic Salary. \nTotal salary= {hand_on-deduct}")
    else:
        print("No additional attendance deduction applies.")

    
# 1. Calculate the net salary of every employee.
    Net_Salary = details['Basic Salary'] + hra + da - pf - details[' Attendance Percentage']
    print(f"Your net salary is: {Net_Salary}")

    details['Net Salary'] = Net_Salary
# 2. Display employees whose net salary exceeds â‚¹40,000.
    
    print("-" * 40)
    if Net_Salary>40000:
        print(f"ID: {e_id} | {details['Employee Name']} | Net Salary: ₹{Net_Salary}")


# 3. Display employees with attendance below 75%.
    print("-" * 40)
    if details[' Attendance Percentage']<75:
        print(f"{details['Employee Name']} attendance below 75%")


# 4. Calculate the total salary expenditure for each department.
print("\n4. Total Salary Expenditure by Department")
print("-" * 40)
dept_total = {}                              # created ONCE, before the loop
for e_id, details in employee.items():
    dept = details['Department']
    sal = details['Net Salary']

    if dept in dept_total:
        dept_total[dept] += sal
    else:
        dept_total[dept] = sal

for dept, total in dept_total.items():
    print(f"{dept} : ₹{total}")


# 5. Find the employee receiving the highest net salary.
top_id=0
top_salary=0
for e_id, details in employee.items():
    if details['Net Salary']>top_salary:
        top_salary+=details['Net Salary']
        top_id=e_id
print(f"ID: {top_id} | {employee[top_id]['Employee Name']} | Net Salary: ₹{top_salary}")

'''

'''
Q4. Shopping Cart and Customer Billing System
Create a nested dictionary containing at least 5 customers.

Each customer should have:
- Customer Name
- City
- Purchased Products
For every product, store:
- Product Name
- Price
- Quantity
Tasks:
1. Calculate the total purchase amount for every customer.
2. Apply a discount based on the total purchase amount:
   - Below â‚¹2,000: No Discount
   - â‚¹2,000 to below â‚¹5,000: 5% Discount
   - â‚¹5,000 to below â‚¹10,000: 10% Discount
   - â‚¹10,000 and above: 15% Discount
3. Display the final bill for each customer.
4. Find the customer who spent the highest amount before discount.
5. Calculate the total revenue collected after discounts.
Additional Condition:
Display each customer's name, city, total purchase amount, discount amount, and final payable amount.

customer={
    1:
    {'name':'niranjan','city':'Anagar',' Purchased Products':{'Product Name':'Sourdough bread','Price':5000,'Quantity':3}},
    2:
    {'name':'Harshad','city':'Pune',' Purchased Products':{'Product Name':'Cheddar cheese','Price':200,'Quantity':10}},
    3:
    {'name':'Nikhil','city':'Pune',' Purchased Products':{'Product Name':'Potato chips','Price':300,'Quantity':7}},
    4:
    {'name':'Nilesh','city':'Mumbai',' Purchased Products':{'Product Name':'Sourdough bread','Price':500,'Quantity':4}},
    5:
    {'name':'Piya','city':'Nashik',' Purchased Products':{'Product Name':'Potato chips','Price':300,'Quantity':11}}}


# 1. Calculate the total purchase amount for every customer.
for c_id,details in customer.items():
         
    product=details[' Purchased Products']
    total=product['Price']*product['Quantity']
    print(f"""
name: {details['name']} | product: {product['Product Name']} | Price: {product['Price']} | Quantity: {product['Quantity']} | Total: {total}
""")
    # 2. Apply a discount based on the total purchase amount:
     
    if total<2000:
           dic=0
    elif total>=2000 and total<=5000:
        dic=total*5/100
    elif total>=5000 and total<=10000:
        dic=total*10/100
    elif total>=10000:
        dic=total*15/100
    # 3. Display the final bill for each customer.
    print(f"Discount: {dic} | Final bill: {total-dic}")
    print("-"*60)
    

    # 4. Find the customer who spent the highest amount before discount.
high_id=0
high_spent=0
for c_id,details in customer.items():
      product=details[' Purchased Products']
      total=product['Price']*product['Quantity']

      if total>high_spent:
        high_spent=total
        high_id=c_id
print(f"{high_id} Name: {customer[high_id]['name']} spend High amount {high_spent}")

# 5. Calculate the total revenue collected after discounts.
print("-"*60)
final_bill=[]
total_revenue=0
for c_id,details in customer.items():      
    product=details[' Purchased Products']
    total=product['Price']*product['Quantity']

    if total-dic>total_revenue:
        final_bill.append(total-dic)
print(f"total revenue collected after discounts: {sum(final_bill)}")
'''

'''
Q5. Training Institute Lead Management System
Create a dictionary containing at least 10 student leads for a training institute.

Store:
- Lead ID
- Student Name
- Course
- Lead Source
- Counselor Name
- Lead Status
Use the following lead statuses:
- New
- Contacted
- Interested
- Converted
- Not Interested
Tasks:
1. Display all leads with their details.
2. Count the total leads for each status.
3. Calculate the conversion percentage.
   Conversion Percentage = (Converted Leads / Total Leads) Ã— 100
4. Find the counselor who has handled the highest number of converted leads.
5. Display course-wise lead counts and identify the course with the highest number of converted leads.
'''
leads = {
    1:  {'Student Name': 'Rohan',   'Course': 'Python',        'Lead Source': 'Website',   'Counselor Name': 'Neha',   'Lead Status': 'New'},
    2:  {'Student Name': 'Sakshi',  'Course': 'Data Science',  'Lead Source': 'Instagram', 'Counselor Name': 'Amit',   'Lead Status': 'Contacted'},
    3:  {'Student Name': 'Aditya',  'Course': 'Java',          'Lead Source': 'Referral',  'Counselor Name': 'Neha',   'Lead Status': 'Interested'},
    4:  {'Student Name': 'Pooja',   'Course': 'Web Development','Lead Source': 'Facebook',  'Counselor Name': 'Rahul',  'Lead Status': 'Converted'},
    5:  {'Student Name': 'Vikram',  'Course': 'Python',        'Lead Source': 'Walk-in',   'Counselor Name': 'Amit',   'Lead Status': 'Not Interested'},
    6:  {'Student Name': 'Sneha',   'Course': 'Data Science',  'Lead Source': 'Website',   'Counselor Name': 'Rahul',  'Lead Status': 'Converted'},
    7:  {'Student Name': 'Karan',   'Course': 'Java',          'Lead Source': 'Instagram', 'Counselor Name': 'Neha',   'Lead Status': 'Contacted'},
    8:  {'Student Name': 'Isha',    'Course': 'Web Development','Lead Source': 'Referral',  'Counselor Name': 'Amit',   'Lead Status': 'Interested'},
    9:  {'Student Name': 'Mayur',   'Course': 'Python',        'Lead Source': 'Facebook',  'Counselor Name': 'Rahul',  'Lead Status': 'New'},
    10: {'Student Name': 'Ritu',    'Course': 'Data Science',  'Lead Source': 'Walk-in',   'Counselor Name': 'Neha',   'Lead Status': 'Contacted'},
}

#  Display all leads with their details.
for s_id,details in leads.items():
    print(f"""
ID: {s_id} | Student Name: {details['Student Name']} | Course: {details['Course']} | Lead Source: {details['Lead Source']} |
 Counselor name: {details['Counselor Name']} | Lead Status: {details['Lead Status']} 
""")

# 2. Count the total leads for each status.
contacted=0
new=0
interested=0
not_interested=0
converted =0
for s_id,details in leads.items():
    status=details['Lead Status']
    if status=='Contacted':
        contacted+=1
    elif status=='New':
        new+=1
    elif status=='Interested':
        interested+=1
    elif status=='Not Interested':
        not_interested+=1
    elif status=='Converted':
        converted+=1

print(f'''
total leads of contacted: {contacted}
total leads of New: {new}
total leads of Interested: {interested}
total leads of Not Interested: {not_interested}
total leads of Converted: {converted}
''')
    # 3. Calculate the conversion percentage.
total=converted+new+interested+not_interested+contacted
conversion_percentage=(converted/total)*100
print(f"conversion percentage: {conversion_percentage}%")
    
# 4. Find the counselor who has handled the highest number of converted leads.
high_converte=0
high_id=0
for s_id,details in leads.items():
     status=details['Lead Status']

     if status=='Contacted':
        high_converte+=1
        high_id=s_id

print(f"{high_id} Counselor {details['Counselor Name']} have highest  number of converted leads {high_converte} ")

