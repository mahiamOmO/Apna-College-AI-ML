#tuples are mutuable
#code 1->
tup = (1,2,3,4,5)
print(tup)
print(len(tup))

#code 2 ->
tup = (1,2,3,4,5,"abc",3.14)
print(tup[2])

#code 3 ->
tup = "abc"
print(type(tup)) #output -> <class 'str'>

#code 4 ->
tup = (1,2,3,4,5)
print(tup[0:3])
print(tup[:3])
print(tup[:])

