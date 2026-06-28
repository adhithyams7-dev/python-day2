data = []
data.append("Adhithya")
data.append("Ajith")
print("After Create:",data)

print("Reading Data:")
for item in data:
    print(item)

data[0] ="Adhithya Updated"
print("After Update:",data)

data.remove("Ajith")
print("After Delete:",data)