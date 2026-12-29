import json

d = {
    "name": "john",
    "age": 36,
    "isTeacher": True,
}

# Write Python dictionary into JSON file
with open("data.json", "w") as file:
    json.dump(d, file, indent=4,sort_keys=True)



print(d)
print(type(d))