#code 1 ->
tup = (1,2,3,4,5)
for val in tup:
    print(val)

#code 2 ->
tup = (1,2,3,4,5)
sum = 0
for val in tup:
    sum += val
print(f"sum of vals in {sum}")


# t.index(val)  -> returns qst occurance idx
# t.count(val) -> count total occurance 

#code 3 ->
tup = (1,2,2,3,2,4)
print(tup.index(2)) #output -> 1

#code 4 ->
tup = (1,2,2,3,2,4)
print(tup.count(2)) #output -> 3

