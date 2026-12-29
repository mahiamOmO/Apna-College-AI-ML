data = True
line = 1
word = "Store"
with open("sample.txt","r") as file:
    while data:
    data = f.readline()
    if("Python" in data):
        print(f"{word} found at line {line}")
        break
    line +=1

