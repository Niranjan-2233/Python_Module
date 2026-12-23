customers = {
    101: {
        "name": "Rahul",
        "units": 250,
        "paid": 1000
    },
    102: {
        "name": "Priya",
        "units": 180,
        "paid": 500
    },
    103: {
        "name": "Amit",
        "units": 400,
        "paid": 2000
    },
    104: {
        "name": "Sneha",
        "units": 120,
        "paid": 0
    }
}

print("========== ELECTRICITY BILL SYSTEM ==========")
# total_bill={}
while True:
    print(f'''
1. Show All Customers
2. View Customer Bill
3. Calculate Bill for All Customers
4. Make Payment
5. Check Pending Amount
6. Show Collection Summary
7. Exit

''')
    user=int(input("Enter your choice: "))
    print('-'*70)
    if user==1:
        # Display customer ID, customer name, units consumed, and amount already paid.
        for id,details in customers.items():
            print(f'''
customer ID: {id}
Customer name: {details['name']}
Units consumed: {details['units']}
amount already paid: {details['paid']}
''')
            print('-'*70)


    elif user==2:
        
        # •	Calculate the electricity bill based on units consumed using these rates
        ask=int(input("Enter coustomer ID: "))
        if ask in customers:
            details=customers[ask]
            paid=details['paid']
            unit=details['units']

            if unit<=100:
                    t=unit*3
                    
            elif unit>=101 and unit<=200:
                    t=100*3 + (unit-100)*5 
                    
            elif unit>200:
                    t=100*3 + 200*5+ (unit-200)*8
                  
            Pending_Amount = t - paid
            print(f"""
            Total electricity bill: {t}
            Amount already paid: {paid}
            Pending amount: {Pending_Amount}
            """)
        else:
            print('Invelide ID')
            

      
    elif user==3:
        for id, details in customers.items():
            details=customers[id]
            paid=details['paid']
            unit=details['units']

            if unit<=100:
                    t=unit*3
                    
            elif unit>=101 and unit<=200:
                    t=100*3 + (unit-100)*5 
                    
            elif unit>200:  
                    t=100*3 + 200*5+ (unit-200)*8
                
            Pending_Amount = t - paid
            print(f"""
            Name :{details['name']}
            Units consumed: {details['units']}
            Total electricity bill: {t}
            Amount already paid: {paid}
            Pending amount: {Pending_Amount}

                """)
            customers[id]['total bill']=t
            customers[id]['pending amount']=Pending_Amount
             
    elif user==4:
        
        ask=int(input("Enter coustomer ID: "))
        if 'pending amount' in customers[ask]:
            if ask in customers:
                c_paid=customers[ask]['paid']
                c_pending=customers[ask]['pending amount']
                pay=int(input("Enter payment amount: "))
                successful=0
                if pay>=0:
                    if pay<=c_pending:
                        print('Payment successfull')
                        successful=1
                    else:
                        print('Paymnet not acceptable')
                    
                if successful==1:
                    update_paid=c_paid+pay
                    update_pending=c_pending-pay
                    customers[ask]['paid']=update_paid     
                    customers[ask]['pending amount']=update_pending    
            else:
                print("Inviled ID")
        else:
             print("First Calculate Bill for All Customers")

         

    elif user==5:
        ask=int(input("Enter customer ID: "))
        if ask in customers:
               c_paid=customers[ask]['paid']
               c_pending=customers[ask]['pending amount']
               if c_pending==0:
                    print('Bill Cleared!!')
               else:
                    print(f'Pending payment : {c_pending}')
        else:
             print('Inviled ID')
            

    elif user==6:
        total_customer=0
        unit_consumed=0
        total_bill=0
        amount_collected=0
        pending_amount=0
        for id,details in customers.items():
             total_bill+=1
             if details['total bill']:
                  total_bill+=details['total bill']
             elif details['units']:
                  unit+=details['units']
             elif details['paid']:
                  amount_collected+=details['paid']
             elif details['pending amount']:
                  pending_amount+=details['pending amount']
        print(f'''
Total customer={total_customer}
Total electricity units consumed= {unit_consumed}
Total billing amount= {total_bill}
Total amount collected= {amount_collected}
Total pending amount= {pending_amount}

''')

    elif user==7:
        break

print(customers)

# c={101: {'name':'niranjan','age':23}}
# print(c[101]['name'])