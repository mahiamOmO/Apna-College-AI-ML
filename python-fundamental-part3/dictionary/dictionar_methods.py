#dictionary methods

#1. d.keys()   #return all keys
#2. d.values() #return all values
#3.d.items()  #return (keys,val) pairs
#4.d.get(val)  #return vall accessed by key
#5. d.update(new_item)  #adds new item to dict

# Dictionary Methods

info = {
    "name": "Mahia",
    "cgpa": 9.2,
    "subjects": ["math", "science"],
    3.14: "PI"
}

dict_keys = info.keys() # returns all keys

print(info.keys())
print(dict_keys)

dict_keys = list(info.keys()) # convert dict_keys to list
print(type(dict_keys))

dict_vals = list(info.values()) # returns all values
print(dict_vals)

dict_items = info.items() # returns (key, value) pairs
print(dict_items)
print(info.get("cgpa")) # returns value accessed by key
print(info.get("cgpa2")) # returns None if key not found
print("End of code")
print(info.get("cgpa"))
print("End of code")

info.update({
    "city": "Delhi",
})
print(info)