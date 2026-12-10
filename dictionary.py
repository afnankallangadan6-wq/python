data={"name":"nik","age":20}
data["city"]="delhi"
print(data)

data={"name":"nik","age":20}
data["age"]=25
print(data)

d={"a":1,"b":2}
result=list(d.items())
print(result)

d={"a":1,"b":2,"c":3}
print(len(d))

data={"name":"nik","age":20}
print(d.get("salary"))

d={
    "name":"rahul",
    "marks":{"maths":90,
             "science":85
             }
             }
print(d["marks"]["science"])

d["marks"]["science"]=85
print(d)

d["marks"]["english"]=88
print(d)

del d["marks"]["science"]
print(d)