import json

data={"name":"Adhithya","age":21}

with open("data.json","w") as f:
    json.dump(data,f)

with open("data.json","r") as f:
    result=json.load(f)
print(result)