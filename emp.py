# employee_db = {
#     101:{"name":"Vaibhav Patil","department":"Faculty","salary":"100000","experience":"4 year"}
#     }

# print("Employe Management System".center(100,'-'))

# while True:
#     print(f'''
#     1.Add Employee Record
#     2.Display Employee Records
#     3.Update Employee Record
#     4.Delete Employee Record
#     5.Search Employee Record
#     6.filter by
#     7.Logout
#     ''')

#     ch = int(input("Enter Your Choice: "))

#     if ch == 1:
#         nm = input("Name: ")
#         dep = input("Deapartment: ")
#         sal = eval(input("Salary: "))
#         exp = eval(input("Experience: "))
#         #var[key]=value
#         id = 101 + len(employee_db)
#         employee_db[id] = {"name":nm,"department":dep,"salary":sal,"experience":exp}
#         print("Added.....")

#     elif ch==2:
#         print("-"*105)
#         print(f'|{"Emp_Id":^20}|{"Emp_Name":^20}|{"Department":^20}|{"Salary":^20}|{"Experience":^20}|')
#         print("-"*105)
#         for id,details in employee_db.items():
#             print(f'|{id:^20}|{details['name']:^20}|{details['department']:^20}|{details['salary']:^20}|{details["experience"]:^20}|')
#             print("-"*105)
#     elif ch==3:
#         id = int(input("Enter Id: "))
#         print('''
#             1.Name
#             2.Department
#             3.Salary
#             ''')
#         ch = int(input("Enter Your Choice: "))
#         if ch==1:
#             uname = input("Enter Name: ")
#             #var[key]=uvalue
#             employee_db[id]['name']=uname
#             print("updated.....")
#         elif ch==2:
#             udep = input("Enter Department: ")
#             employee_db[id]['department']=udep
#             print("updated.....")
#         elif ch==3:
#             pass
#         else:
#             print("Invalid Input")
#     elif ch==4:
#         id = int(input("Enter Id: "))
#         employee_db.pop(id)
#         print("deleted....")
#     elif ch==5:
#         id = int(input("Enter Id: "))
#         print("-"*105)
#         print(f'|{"Emp_Id":^20}|{"Emp_Name":^20}|{"Department":^20}|{"Salary":^20}|{"Experience":^20}|')
#         print("-"*105)  
#         print(f'|{id:^20}|{employee_db[id]['name']:^20}|{employee_db[id]['department']:^20}|{employee_db[id]['salary']:^20}|{employee_db[id]['experience']:^20}|') 
#         print("-"*105)    
#     elif ch==6:
#         dep = input("enter department: ")
#         print("-"*105)
#         print(f'|{"Emp_Id":^20}|{"Emp_Name":^20}|{"Department":^20}|{"Salary":^20}|{"Experience":^20}|')
#         print("-"*105)
#         for id,details in employee_db.items():
#             if details['department']==dep:
#                 print(f'|{id:^20}|{details['name']:^20}|{details['department']:^20}|{details['salary']:^20}|{details["experience"]:^20}|')
#                 print("-"*105)

#     elif ch==7:
#         break
#     else:
#         print("Invalid Input")


Gadget_store={1:{"Product name":'Vectous',"Category":'laptop','Brand':'hp','Price':234563,'Quantity':12}}
print("Gadget store Management".center(70,"-"))
while True:
    print(f'''
    1.Add product
    2.Update products
    3.Search products
    4.Display all products
    5.Outoff stock products
    6.Delete Items
    7.Logout
    ''')
    print("-"*100   )
    user=int(input("Enter your choise: "))

    if user==1:
        pname=input("Enter product name: ")
        category=input("Enter category: ")
        brand=input("Enter Brand: ")
        pprice=int(input("Enter price: "))
        p_quantity=int(input("Enter quantity: "))
        id=1+len(Gadget_store)
        Gadget_store[id]={"Product name":pname,"Category":category,'Brand':brand,'Price':pprice,'Quantity':p_quantity}
        print("Data added successfully")
        

    elif user==2:
        print(f'''
What you wan't to update
1.Product name
2.Category
3.Brand
4.Price
5.Quantity
6.Back
''')
        update_user=int(input("Enter your choise: "))
        if update_user==1:
            pro_id=int(input("Enter product Id wanted to update: "))
            pro_name=input("Enter product name: ")
            Gadget_store[pro_id]["Product name"]=pro_name
        elif update_user==2:
             pro_id=int(input("Enter product Id wanted to update: "))
             pro_cat=input("Enter Category name: ")
             Gadget_store[pro_id]["Category"]=pro_cat
        elif update_user==3:
             pro_id=int(input("Enter product Id wanted to update: "))
             pro_brand=input("Enter Brand name: ")
             Gadget_store[pro_id]['Brand']=pro_brand
        elif update_user==4:
            pro_id=int(input("Enter product Id wanted to update: "))
            pro_price=int(input("Enter Price name: "))
            Gadget_store[pro_id]['Price']=pro_price
        elif update_user==5:
            pro_id=int(input("Enter product Id wanted to update: "))
            pro_quantity=int(input("Enter Quantity name: "))
            Gadget_store[pro_id]['Quantity']=pro_quantity
        elif update_user==6:
            break


    elif user==3:
        search=input("Search Brand: ")
        print("-"*125)
        print(f"|{"Product ID":^18}|{"Product Name":^20}|{"Category":^20}|{"Brand":^20}|{"Price":^20}|{"Quantity":^20}|")
        for id,detail in Gadget_store.items():
            if search=='hp':
                print("-"*125)
                print(f"|{id:^18}|{detail["Product name"]:^20}|{detail["Category"]:^20}|{detail["Brand"]:^20}|{detail["Price"]:^20}|{detail["Quantity"]:^20}|")
                print("-"*125)
            elif search=='dell':
                print("-"*125)
                print(f"|{id:^18}|{detail["Product name"]:^20}|{detail["Category"]:^20}|{detail["Brand"]:^20}|{detail["Price"]:^20}|{detail["Quantity"]:^20}|")
                print("-"*125)
            elif search=='boat':
                print("-"*125)
                print(f"|{id:^18}|{detail["Product name"]:^20}|{detail["Category"]:^20}|{detail["Brand"]:^20}|{detail["Price"]:^20}|{detail["Quantity"]:^20}|")
                print("-"*125)
            elif search=='acer':
                print("-"*125)
                print(f"|{id:^18}|{detail["Product name"]:^20}|{detail["Category"]:^20}|{detail["Brand"]:^20}|{detail["Price"]:^20}|{detail["Quantity"]:^20}|")
                print("-"*125)
            else:
                print(f"Product not found ")


        
    elif user==4:
          print("-"*125)
          print(f"|{"Product ID":^18}|{"Product Name":^20}|{"Category":^20}|{"Brand":^20}|{"Price":^20}|{"Quantity":^20}|")
          print("-"*125)
          for id,detail in Gadget_store.items():         
            
            print(f"|{id:^18}|{detail["Product name"]:^20}|{detail["Category"]:^20}|{detail["Brand"]:^20}|{detail["Price"]:^20}|{detail["Quantity"]:^20}|")
            print("-"*125)

        
    elif user==5:
        print("-"*125)
        print(f"|{"Product ID":^18}|{"Product Name":^20}|{"Category":^20}|{"Brand":^20}|{"Price":^20}|{"Quantity":^20}|")
        print("-"*125)
        for id,detail in Gadget_store.items():
            if detail['Quantity']==0:
                print(f"|{id:^18}|{detail["Product name"]:^20}|{detail["Category"]:^20}|{detail["Brand"]:^20}|{detail["Price"]:^20}|{detail["Quantity"]:^20}|")
                print("-"*125)
                
    elif user==6:
        user=int(input("Enter ID of product want to delete: "))
        Gadget_store.pop(user)
        print(f"Information of Product {user} was successfully deleted")
    elif user==7:
        break
# print("-"*125)
# print(f"|{"Product ID":^18}|{"Product Name":^20}|{"Category":^20}|{"Brand":^20}|{"Price":^20}|{"Quantity":^20}|")
# print("-"*125)
