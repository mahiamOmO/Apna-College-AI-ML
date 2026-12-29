info = {
    ("Alice","Math"),
    ("Bob","Science"),
    ("Alice","Science"),
    ("Charlie","Math"),
     ("Bob","Math"),
    ("Bob","English"),
    ("Charlie","English"),


}

courses_set = set()
for tup in info:
    courses_set.add(tup[1]) 
    #print(tup[0]) #name
    #print(tup[1]) #course

print(courses_set)

courses_set = set()

for name,courses in info:
    print(name,courses)


for name,course in info:
    if(course == "English"):
        print(name,course)

