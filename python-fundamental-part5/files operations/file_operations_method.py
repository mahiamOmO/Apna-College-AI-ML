f = open("sample_file2.txt","a") #file object

f.write("\nNew text being appended\n to the file")

print(f.read())

f.close()