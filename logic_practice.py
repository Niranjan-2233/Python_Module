'''
Python Dictionary Practice Tasks – Banking System
Task 1: Bank Account Balance Analysis
A bank maintains customer account numbers and their current account balances.
accounts = {    1001: 45000,    1002: 12000,    1003: 78000,    1004: 25000,    1005: 8500}
Write a Python program to perform the following operations:
1.	Create two dictionaries: high_balance and low_balance.
2.	If the account balance is greater than or equal to ₹30,000, store the account in high_balance. Otherwise, store it in low_balance.
3.	Calculate the total balance of all bank accounts.
4.	Calculate the average account balance.
5.	Print both dictionaries, the total balance, and the average balance.

'''
# accounts = {    1001: 45000,    1002: 12000,    1003: 78000,    1004: 25000,    1005: 8500}
# high_balance={}
# low_balance={}
# total_bal=0
# for enp,val in accounts.items():
#     if val>=30000:
#         high_balance[enp]=val
#     else:
#         low_balance[enp]=val
#     total_bal+=val

# count=0
# for enp,val in accounts.items():
#     if enp:
#         count+=1
# avg=total_bal/count
# print(high_balance)
# print(low_balance)
# print(total_bal)
# print(count)
# print(avg)

'''
Task 2: Bank Interest Calculation
A bank wants to calculate annual interest for its customers based on their account balances.
accounts = {    'Rahul': 50000,    'Priya': 80000,    'Amit': 25000,    'Sneha': 120000,    'Vishal': 40000}
Write a Python program to apply the following rules:
1.	If the balance is greater than or equal to ₹1,00,000, calculate interest at 8% per annum.
2.	If the balance is between ₹50,000 and ₹99,999, calculate interest at 6% per annum.
3.	If the balance is below ₹50,000, calculate interest at 4% per annum.
4.	Store each customer's interest amount in a new dictionary named interest_amount.
5.	Calculate the final balance after adding the interest.
6.	Store the final balances in updated_accounts and print both dictionaries.

'''
# accounts = {    'Rahul': 50000,    'Priya': 80000,    'Amit': 25000,    'Sneha': 120000,    'Vishal': 40000}
# # 	If the balance is greater than or equal to ₹1,00,000, calculate interest at 8% per annum.
# interest_amount={}
# updated_accounts={}
# for name,val in accounts.items():
#     if val>=100000:
#         inter=val*8/100
#         final=val+inter
#         print(f"Interest per annum 8%= {name}:{inter} \nFinal amount= {final}Rs")
#         interest_amount[name]=inter
#         updated_accounts[name]=final
# # 	If the balance is between ₹50,000 and ₹99,999, calculate interest at 6% per annum.
#     elif val>50000 and val<99999:
#         inter=val*6/100
#         final=val+inter
#         print(f"Interest per annum 6%= {name}:{inter} \nFinal amount= {final}Rs")
#         interest_amount[name]=inter
#         updated_accounts[name]=final
# # If the balance is below ₹50,000, calculate interest at 4% per annum.
#     elif val<50000 :
#         inter=val*4/100
#         final=val+inter
#         print(f"""
# Interest per annum 4% = {name}:{inter}
# Final amount= {final}Rs

# """)

#         interest_amount[name]=inter
#         updated_accounts[name]=final
# print(interest_amount)
# print(updated_accounts)


'''
Task 3: ATM Withdrawal Management
A bank stores customer account balances as follows:
accounts = {    101: 25000,    102: 12000,    103: 5000,    104: 40000,    105: 18000}
The bank receives the following withdrawal requests:
withdrawals = {    101: 5000,    102: 15000,    103: 2000,    104: 10000,    105: 8000}
Write a Python program to perform the following operations:
1.	Check whether each customer has sufficient balance for the requested withdrawal.
2.	If sufficient balance is available, deduct the withdrawal amount from the account.
3.	If the balance is insufficient, do not deduct any amount.
4.	Store successful withdrawals in a dictionary named successful_withdrawals.

'''

# accounts = {    101: 25000,    102: 12000,    103: 5000,    104: 40000,    105: 18000}
# withdrawals = {    101: 5000,    102: 15000,    103: 2000,    104: 10000,    105: 8000}

# success={}
# fail={}
# total_amount=0
# for ac_no,bal in accounts.items():
# # Check whether each customer has sufficient balance for the requested withdrawal.
#     if bal>=withdrawals[ac_no]:
#         deduct=bal-withdrawals[ac_no]
#         print(f"""{ac_no}:{bal} sufficient balance for the requested withdrawal.
#         Withdrawal amount: {deduct}
#         """)
#         success[ac_no]=deduct
#         accounts[ac_no]=deduct
#         total_amount+=deduct
#     else:
#         print(f"{ac_no}:{bal} Insufficient balance for the requested withdrawal")
#         fail[ac_no]=bal
#         accounts[ac_no]=deduct


# print(f'''
# successful withdrawal:
# {success}

# failed withdeawal:
# {fail}

# Total amount Withdeawal:
# {total_amount}
# ''')


'''
Task 4: Bank Loan Eligibility and EMI Calculation
A bank maintains customer details and their requested loan amounts.
customers = {    'Rahul': {'income': 45000, 'loan': 500000},    'Priya': {'income': 75000, 'loan': 1200000},    'Amit': {'income': 25000, 'loan': 300000},    'Sneha': {'income': 90000, 'loan': 1500000},    'Vishal': {'income': 35000, 'loan': 800000}}
Write a Python program to perform the following operations:
1.	A customer is eligible for a loan if their monthly income is at least ₹40,000.
2.	Store eligible customers in eligible_customers and others in not_eligible_customers.
3.	For each eligible customer, calculate the annual interest at 10% of the requested loan amount.
4.	Calculate the total repayment amount assuming a one-year simple-interest loan.
Formula:
\[
\text{Total Repayment} = \text{Loan Amount} + \text{Annual Interest}
\]
5.	Store each eligible customer's total repayment amount in a dictionary named repayment_amount.
6.	Calculate the total loan amount requested by all customers.
Print the eligible customers, ineligible customers, repayment amounts, and total requested loan amount.

'''
customers = {    'Rahul': {'income': 45000, 'loan': 500000},    'Priya': {'income': 75000, 'loan': 1200000},    'Amit': {'income': 25000, 'loan': 300000},    'Sneha': {'income': 90000, 'loan': 1500000},    'Vishal': {'income': 35000, 'loan': 800000}}
eligible_customers={}
not_eligible_customers={}
for name,dic in customers.items():

#A customer is eligible for a loan if their monthly income is at least₹40,000.
    if dic['income']>4000:
        print(f"{name} is  eligible for a loan ")
        
        eligible_customers[name]: 
    