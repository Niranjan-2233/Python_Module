'''
ask=int(input("How much employee are working in company: "))
if ask<=0:
       print("Thanks for visiting")
else:
    e_name=[]
    e_salary=[]
    e_experince=[]
    e_dep=[]
    e_bonus=[]
    for i in range(ask):
        name=input("Enter name: ")
        e_name.append(name)
        dep=input("Enter Department: ")
        e_dep.append(dep)
        m_salary=int(input("Enter salary of employee: "))
        e_salary.append(m_salary)
        year_exp=int(input("Enter year of experince: "))
        e_experince.append(year_exp)
    
        # Calculate annual salary for each employee.
        print("-"*70)
        annual=m_salary*12
        print(f"annual salary: {annual}")
        print("-"*70)


        if year_exp >=10:
                per=annual*20/100
                final_s=annual+per
                e_bonus.append(final_s)
        elif year_exp >=5:
                per=annual*10/100
                final_s=annual+per
                e_bonus.append(final_s)
        elif year_exp<5:
                per=annual*5/100
                final_s=annual+per
                e_bonus.append(final_s)
        print(f"Experience based bonuses: {per} | Final salary: {final_s}")
        print("-"*70)

    # Calculate total company annual payroll.
    annual_payroll=0
    for a in e_bonus:
        annual_payroll+=a
    print(f"company total annual payroll: {annual_payroll} ")
    print("-"*70)

    # Find the employee with the highest final annual salary.
    highest = e_bonus[0]
    lowest = e_bonus[0]

    high_index = 0 
    low_index = 0

    for i in range(len(e_bonus)):

        if e_bonus[i] > highest:
            highest = e_bonus[i]
            high_index = i

        if e_bonus[i] < lowest:
            lowest = e_bonus[i]
            low_index = i

    print(f"Highest salary employee: {e_name[high_index]}")
    print(f"Highest final annual salary: ₹{highest}")

    print(f"Lowest salary employee: {e_name[low_index]}")
    print(f"Lowest final annual salary: ₹{lowest}")
    print('-'*70)
    # Calculate average final annual salary.
    total=0
    for i in e_bonus:
        total+=i    
    f_annual=total/len(e_bonus)
    print(f"average final annual salary: {f_annual}")
    print('-'*70)

    # Count employees whose final annual salary is above ₹5,00,000.
    count=0
    for i in e_bonus:
        if i>500000:
                count+=1
    print(f"employees whose final annual salary is above ₹5,00,000: {count}")

    # Display employees whose experience is at least 5 years.
    for i in range(len(e_experince)):
        if e_experince[i]>=5:
                print(f"employees whose experience is at least 5 years: {e_name[i]}")
'''
                
'''
Real-world scenario: An e-commerce company wants to analyse its daily sales performance.
Requirements
1. Ask how many orders were placed.
2. For each order, accept:
   - Customer name
   - Product name
   - Product price
   - Quantity purchased
3. Store customer names, product names and final order amounts in separate lists.
4. Calculate the total revenue generated.
5. Find the highest-value and lowest-value orders.
6. Calculate the average order value.
7. Count orders worth more than ₹5,000.
8. Display customers whose order value is above the average.
9. Calculate total products sold (sum of quantities).
10. Display orders where quantity is greater than 3.
11. Calculate total revenue from orders worth more than ₹10,000.
Rules
- Use lists, loops and conditional statements.
- Don't use max(), min() or count().
- Don't use dictionaries or functions.
- Use indexes to connect customer names, product names and order amounts.
- Handle zero orders.
'''

# print("E-commerce Sales Analysis System".center(70,"="))
# ask=int(input(" Ask how many orders were placed: "))
# if ask<=0:
      
#     print("Thanks from E-commerce Sales Analysis System")

# else:
#     coustomer=[]
#     product=[]
#     final_amount=[]
#     sum_quantity=[]

#     for i in range(ask):
#         print("-"*70)
#         name=input("Customer name: ")
#         coustomer.append(name)
#         Product_name=input("Product name: ")
#         product.append(Product_name)
#         price=int(input("Product price: "))
#         quantity=int(input("Enter Quantity: "))
#         sum_quantity.append(quantity)

#         total=price*quantity
#         final_amount.append(total)
#         print(f"total amount: {total}")

#     #    Calculate the total revenue generated.
#     print("-"*70)
#     total_revenue=0
#     for t in final_amount:
#         total_revenue+=t
#     print(f"total revenue generated: {total_revenue}")

#     # Find the highest-value and lowest-value orders.
#     print("-"*70)
#     higest=final_amount[0]
#     lowest=final_amount[0]

#     higest_index=0
#     lowest_index=0

#     for v in range(len(final_amount)):
#         if final_amount[v]>higest:
#                 higest=final_amount[v]
#                 higest_index=v
#         elif final_amount[v]<lowest:
#                 lowest=final_amount[v]
#                 lowest_index=v 
#     print(f"Highest value: {higest} | Order: {product[higest_index]}")
#     print(f"Lowest value: {lowest} | Order: {product[lowest_index]}")
#     print(final_amount)
#     # Calculate the average order value.
#     print("-"*70)
#     average=total_revenue/len(final_amount)
#     print(f"Average order value: {average:.2f}")

#     #  Count orders worth more than ₹5,000.
#     print("-"*70)
#     count=0
#     for c in final_amount:
#         if c>5000:
#                 count+=1
#     print(f"orders worth more than ₹5,000: {count}")


#     # Display customers whose order value is above the average.
#     print("-"*70)
#     for a in range(len(final_amount)):
#         if final_amount[a]>average:
#                 print(f"customers whose order value is above the average: {coustomer[a]}")

#     # Calculate total products sold (sum of quantities).
#     print("-"*70)
#     sum=0
#     for q in sum_quantity:
#         sum+=q
#     print(f"total products sold: {sum}")

#     # Display orders where quantity is greater than 3.
#     print("-"*70)
#     for g in range(len(sum_quantity)):
#         if sum_quantity[g]>3:
#                 print(f"orders where quantity is greater than 3: {product[g]}")

#     # Calculate total revenue from orders worth more than ₹10,000.
#     print("-"*70)
#     revenue=0
#     for r in final_amount:
#         if r>10000:
#                 revenue+=r
#     print(f"total revenue from orders worth more than ₹10,000: {revenue}")

print(hex(10), oct(10), bin(10))
