import json

py_obj = {
    "name": "John",
    "isTeacher": True,
}

json_str = '{"name":"shradha","isTeacher":true}'

py_obj = json.loads(json_str)
print(type(py_obj), py_obj)

json_str = json.dumps(py_obj)
print(type(json_str), json_str)