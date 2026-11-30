'''
list: list is a collection of element within []. it is comma separated value. it is collectable data type. We can store duplicate values. it is hetrogenus where store different types of data like:- list,string,floot,bool,integer,etc..
'''

name=["niranjan","somnath","waman"]
print(type(name))
print(name)
number=[12,34,54,65]
print(type(number))

# immutable:- the original variable can't change in immutable
name="the keeran academy"
name2=name.replace("ee","i")
print(name)#the keeran academy
print(name2)#the kiran academy

#mutable:- the original variable change in mutable.
number=[10,20,33,40]
number[2]=30
print(number)#[10, 20, 30, 40]

