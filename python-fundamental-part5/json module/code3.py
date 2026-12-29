import json

with open("data.json", "r") as file:
    py_obj = json.load(file)

print(py_obj)
print(type(py_obj))