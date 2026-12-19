products = {
    101: {"name": "Laptop", "price": 45000},
    102: {"name": "Mouse", "price": 500},
    103: {"name": "Keyboard", "price": 1200},
    104: {"name": "Monitor", "price": 8000},
    105: {"name": "Headphones", "price": 1500}
}
your_cart={}
print("SHOPPING CART SYSTEM".center(70,"="))
while True:
    print('''
    1. Show Product List
    2. Add Product to Cart
    3. View Cart
    4. Remove Product from Cart
    5. Generate Bill
    6. Exit
''')
    user=int(input("Enter your choise: "))

    if user==1:
        for id,details in products.items():
            print(f"{id}= name: {details['name']} | Price:{details['price']} ")


    elif user==2:
        id=int(input("Enter Product Id: "))
        if id in products:
            quantity=int(input("Enter Quantity: "))
            pname=products[id]['name']
            price=products[id]['price']

            if id not in your_cart:
                your_cart[id]={'name':pname,'price':price,'Quantity':quantity}
                print("Added successfull")

            else:
                your_cart[id]['Quantity']=your_cart[id]['Quantity']+quantity

        
    elif user==3:
        print("---------->Cart<------------")
        for id,details in your_cart.items():
            subtotal=details['price']*details['Quantity']
            print(f"{id} | name: {details['name']} | price: {details['price']} | Quantity: {details['Quantity']} | Sub-Total: {subtotal} ")
    elif user==4:
        id=int(input("Enter product ID to delete: "))
        if id in your_cart:
         your_cart.pop(id)
        else:
            print("Invalid ID")


    elif user==5:
        print("--------->Final Bill<-----------")
        total=0
        for id,details in your_cart.items():
            subtotal=details['price']*details['Quantity']
            total+=subtotal
            print(f"{id} | name: {details['name']} | price: {details['price']} | Quantity: {details['Quantity']} | Sub-Total: {subtotal} ")
        dicount=0
        if total>10000:
            dic=total*10/100
            total-=dic
        print("Total amount",total)
        print("Dicount amount",dic)
    elif user==6:
        print("Thank you for shopping")
        break
print(your_cart)