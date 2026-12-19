'''
Bank Account Management Using Dictionary and List
Create the following dictionary:

accounts = {    1001: {"name": "Rahul", "balance": 25000, "transactions": [5000, -2000, 3000]},    1002: {"name": "Sneha", "balance": 40000, "transactions": [10000, -5000, 2000]},    1003: {"name": "Amit", "balance": 18000, "transactions": [3000, -1000, 500]},    1004: {"name": "Priya", "balance": 55000, "transactions": [15000, -3000, 4000]},    1005: {"name": "Rohit", "balance": 12000, "transactions": [2000, -500, 1000]}}


Perform the following tasks:
1. Print all account numbers and account holders' names.
2. Display the balance of account 1003.
3. Print all transactions of every account.
4. Calculate the total of the transaction amounts for each account using a loop.
5. Add a new transaction of 2000 to account 1001.
6. Add a withdrawal transaction of -1500 to account 1002.
7. Update the balance of account 1004 to 60000.
8. Add a new bank account with account number 1006.
9. Delete account 1005.
10. Create a list of all account holder names.
11. Create a list of all account balances.
12. Calculate the total balance of all accounts using a loop.
13. Display the number of transactions for each account using len().
14. Copy the transaction list of account 1003 and append a new transaction.
15. Display all account details using a nested for loop.


Task 5: Shopping Cart Using List and Dictionary
Create the following list of dictionaries:
cart = [    {"pname": "Laptop", "price": 55000, "quantity": 1},    {"pname": "Mouse", "price": 800, "quantity": 2},    {"pname": "Keyboard", "price": 1500, "quantity": 1},    {"pname": "Monitor", "price": 12000, "quantity": 2},    {"pname": "Headphones", "price": 2000, "quantity": 3}]


Perform the following tasks:
1. Print all product names using a for loop.
2. Print each product's name, price, and quantity.
3. Calculate the total amount for each product using price * quantity.
4. Calculate the grand total of the shopping cart using a loop.
5. Add a new product dictionary to the cart using append().
6. Insert a new product at index 2 using insert().
7. Remove the "Keyboard" record using remove().
8. Remove the last product using pop().
9. Update the quantity of "Mouse" to 3.
10. Update the price of "Monitor" to 11500.
11. Create a list of all product names.
12. Create a list of all product prices.
13. Create a list of all product quantities.
14. Display the first three products using slicing.
15. Display the last two products using slicing.
16. Reverse the cart using reverse().
17. Copy the cart using copy() and display both lists.
18. Calculate the total quantity of products using a loop.


accounts = {   
    1001: {"name": "Rahul", "balance": 25000, "transactions": [5000, -2000, 3000]},    
    1002: {"name": "Sneha", "balance": 40000, "transactions": [10000, -5000, 2000]},    
    1003: {"name": "Amit", "balance": 18000, "transactions": [3000, -1000, 500]},   
    1004: {"name": "Priya", "balance": 55000, "transactions": [15000, -3000, 4000]},    
    1005: {"name": "Rohit", "balance": 12000, "transactions": [2000, -500, 1000]}}

# Print all account numbers and account holders' names.
for id,details in accounts.items():
    print(f"{id} : {details["name"]}")

# Display the balance of account 1003.
print(f"balance of account 1003: {accounts[1003]["balance"]}")

# Print all transactions of every account.
for id,details in accounts.items():
    print(f"All transactions: {details[ "transactions"]}")

#  Calculate the total of the transaction amounts for each account using a loop.
print("-"*70)
for id,details in accounts.items():
    print(f"total of the transaction amounts {sum(details["transactions"])}")

print("-"*70)
# Add a new transaction of 2000 to account 1001.
accounts[1001]["transactions"].append(2000)
print(accounts[1001]["transactions"])
accounts[1001]["balance"]+=2000


# Add a withdrawal transaction of -1500 to account 1002.
accounts[1002]["transactions"].append(-1500)
accounts[1002]["balance"]-=1500
print(accounts[1002]["transactions"])
print(accounts[1002]["balance"])


# Update the balance of account 1004 to 60000.
print("-"*70)
accounts[1004]["balance"]=60000
print(accounts[1004]["balance"])

print("-"*70)
# Add a new bank account with account number 1006.
accounts[1006]={"name": "Niranjan", "balance": 112000, "transactions": [5000, -5000, 11000]}
print(accounts[1006])

#  Delete account 1005.
print("-"*70)
accounts.pop(1005)
print(accounts.keys())

#  Create a list of all account holder names.
print("-"*70)
account_holder=[]
for id,details in accounts.items():
    account_holder.append(details['name'])
print(account_holder)

# Create a list of all account balances.
print("-"*70)
account_balances=[]
for id,details in accounts.items():
    account_balances.append(details['balance'])
print(account_balances)

#  Calculate the total balance of all accounts using a loop.
print("-"*70)
total_balance=0
for id,details in accounts.items():
    t=details["balance"]
    total_balance+=t
print(f"Total balances of all account= {total_balance}")

# Display the number of transactions for each account using len().
print("-"*70)
for id,details in accounts.items():
    print(f"Number of transactions= {len(details['transactions'])}")


# Copy the transaction list of account 1003 and append a new transaction
print("-"*70)
4

#  Display all account details using a nested for loop.
for i,details in accounts.items():
    for d,e in details.items():
        print(e)

print("-"*70)
'''

cart = [    {"pname": "Laptop", "price": 55000, "quantity": 1},    {"pname": "Mouse", "price": 800, "quantity": 2},    {"pname": "Keyboard", "price": 1500, "quantity": 1},    {"pname": "Monitor", "price": 12000, "quantity": 2},    {"pname": "Headphones", "price": 2000, "quantity": 3}]

#  Print all product names using a for loop.
for product in cart:
    print(product['pname'])


#  Print each product's name, price, and quantity.
print('-'*70)
for product in cart:
    print(f"Product: {product['pname']} \nPrice: {product['price']} \nQuantity: {product['quantity']}")

#  Calculate the total amount for each product using price * quantity.
print('-'*70)
for product in cart:
    total=product['price']*product['quantity']
    print(f"total amount for each product: {total}")

print('-'*70)



