# s.add(value) # adds value to set
#s.remove(value) # removes value from set
#s.clear() # removes all elements from set
#s.pop()  #removes random element from set
#s.union(set2) # returns union of two sets
#s.intersection(set2) # returns intersection of two sets

s = {1,2,2,2,3}
s.add(5)     # s.add 5 to the set
print(s)    

s.remove(1)  # s.remove 1 from the set
print(s)

s.clear()   # s.clear removes all elements from the set
print(s)

s = {1,2,2,2,3}
print(s)
s.pop() # s.pop removes a random element from the set
print(s)

s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}
print(s1.union(s2))

s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}
print(s1.intersection(s2))