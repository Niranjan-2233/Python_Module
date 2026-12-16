# s={2,3,4,5,3,32,4}
# s.add(55)
# print(s)
# print(type(s))

# set={2,3.4,True,[3,43,5],{5,586,5,8,9}}
# print(set)
#  set={2,3.4,True,[3,43,5],{5,586,5,8,9}}
#         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# TypeError: unhashable type: 'list' it collect immutable elements(non-changable)

# set method
# s={2,3,445,5,677,6,54,45,67}
# s.add(100)
# print(s)
# s.remove(445)
# print(s)
# s.pop()
# print(s)
# s.discard(400) #print a set but if the giving value is not avaliable then it not gives error like remove() method
# print(s)

# s1={23,44,55,66,76,87,90}
# s2={24,56,76,45,44,77,56}
# s3={23,445,67,44,66,78,56}
# com=s1.intersection(s2,s3)

# x=s1.difference(s2,s3)
# print(x)

# s1={23,44,55,66,76,87,90}
# s2={24,56,76,45,44,77,56}
# x=s1.symmetric_difference(s2)
# print(x)

# s1={23,44,55,66,76,87,90}
# s2={22,33,44,55}
# s3={45,67,55}
# s1.update(s2,s3)
# print(s1)

# Question
# roll={1,2,3,4,5,6,7}
# roll.add(11)
# print(roll)
# roll.remove(1)
# print(roll)


# branch1={"data science","data analytic","muchine learning"}
# branch2={"data science","data analytic","power BI","AWS","C","C++"}
# x=branch1.intersection(branch2)
# print(x)

# v=branch1.difference(branch2)
# print(v)

# b=branch2.difference(branch1)
# print(b)

# branch1.update(branch2)
# print(branch1)

# branch1.difference_update(branch2) #remove the element that found in other set and update the set
# print(branch1)

# branch1.symmetric_difference_update(branch2)
# print(branch1)#remove the common element and make a new set with remming elements in both

# branch1.intersection_update(branch2)
# print(branch1) #remove duplicate and make a new set with remming elements 

# c1={1,2,3,4,5,6,7}
# c2={1,2,3}
# c={1,2,3,59}
# print(c1.issuperset(c2))
# print(c2.issuperset(c1))
# print(c2.issubset(c1))
# print(c2.issubset(c))

# user_dict = {"name": "John", "active": True, "role": "admin"}

# print(set(user_dict))

x = [1, 2]

y = [3, 4]

x.append(y)

print(len(x))