# How to add data in list 
# append--> var.append(value)
# insert--> var.insert(index,value)
# extend-->var.extend([v1,v2,v3....])

# number=[10,20,30,40,60,70]
# number.append(80)
# print(number)

# number=[10,20,30,40,60,70]
# number.insert(4,50)
# print(number)

# number=[10,20,30,40,60,70]
# number.extend([80,90,100])
# print(number)

# How to delete element
# pop-->remove element by indexing. var.remove(index)
# remove--->remove element by value var if the given vale is not present it gives error.var.remove(value)

# number=[10,20,30,40,60,70]
# number.pop(0)
# print(number)

# number=[10,20,30,40,60,70]
# number.remove(30)
# print(number)

# change data using indexing and slicing
number=[20,30,40,50,66,77,88]
# number[3]=10
number[-3:]=[60,70,80]
print(number)

