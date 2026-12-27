#1.I.append(val) ->add an element at the end
#2.I.insert(idx,val) -> insert an element  at idx
#3.I.sort() -> arranges in incresing order
#4.I.reverse() ->  #reverse at the end of the list 

#code 1 -> 
nums = [1,2,3]
nums.append(4)
print(nums) #output -> [1, 2, 3, 4]

#code 2 -> 
nums = [1,2,3,4]
nums.insert(2,10)
print(nums) #output -> [1, 2, 10, 3, 4]

#code 3 ->
nums = [1,2,10,3,4]
nums.sort()     #increasing order
print(nums) #output -> [1, 2, 3, 4, 10]  

#code 
nums = [1,2,3,4,10]
nums.sort(reverse=True) #decreasing order
print(nums) #output -> [10, 4, 3, 2, 1]

#code 4 ->
nums = [1,2,3]
nums.append(4)
nums = [1,2,3,4]
nums.insert(2,10)
print(nums)

nums.reverse()
print(nums) #output -> [4, 3, 10, 2, 1]
