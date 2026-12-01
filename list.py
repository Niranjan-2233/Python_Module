'''
list: list is a collection of element within []. it is comma separated value. it is collectable data type. We can store duplicate values. it is hetrogenus where store different types of data like:- list,string,floot,bool,integer,etc..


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
'''

# List indexing & slicing practice

# district=["ahilynagar","pune","phandharpur","Akolner","Mumbai"]
# print(id(district))
# print(type(district))
# print(district[1])
# print(district[-1])


# number=[10,20,[11,22,33,"kunal",44,55],30,40,50,"Pavan"]
# print(number[1])
# print(number[-2])
# print(number[2][1])
# print(number[-1][2])
# print(number[2][3])

# slicing
# district=["ahilynagar","pune","phandharpur","Akolner","Mumbai"]
# print(district[1:4:1])
# print(district[:3:1])
# print(district[-2:-4:-1])

# number=[10,20,[11,22,33,44,55,[1,2,3,4,5,6],66],30,40,50,60]
# print(number[3])
# print(number[2][0])
# print(number[2][6])
# print(number[2][-2][1])
# print(number[-4:-1:1])
# print(number[1:6:2])
# print(number[2][1:4:1])
# print(number[2][-1:1:-2])
# print(number[2][-2][::-1])

