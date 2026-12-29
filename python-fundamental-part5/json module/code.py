import json
json_str = '{"name": "John", "age": 30, "city": "New York"}'
print(type(json_str))
py_obj = json.loads(json_str)
print(type(py_obj),py_obj)
print(py_obj)