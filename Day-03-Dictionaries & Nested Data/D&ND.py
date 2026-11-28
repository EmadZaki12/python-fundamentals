# Dictionary = collection of {key-value} pairs
#               ordered and changeable . no duplicate

Capitals ={"Egypt" : "Cairo" ,
           "USA" : "Washington D.C" ,
            "Italy" : "Rome" ,
            "Russia" : "Moscow" ,
            "France" : "Paris"
                }

Capitals.update({"India" : "New Delhi"})


print(Capitals.get("Egypt"))

country = input("What capilta do you want : ")
if  country in Capitals :
   print("The capiltal exists")
   print(f"The capital of the {country} is {Capitals[country]}")
else:
   print("The capiltal not exists")    

Capitals.pop("Italy")
Capitals.popitem()

for key in Capitals.keys():
    print(key)

for value in Capitals.values():
    print(value)

items = Capitals.items()
print(items) 
for key , value in Capitals.items():
    print(f"{key} : {value}") 

Capitals.update({"Germany" : "Berlin"})
Capitals["USA"] = "Detroit"
Capitals.pop("France")

print(Capitals)

students = {
            "student1" :{
             "name" : "Emad" , 
             "age" : "20" ,
             "gpa" : "3.0" ,
             "subjects" :["ML" , "Image" , "sql" ,"python" ] ,
             "friends" :{"saif" , "yasser" ,"Bassem"} ,
             "countrys" :("USA" , "Egypt") 
            },
            "student2" :{
              "name" : "Saif" ,
              "age" : "21" ,
              "gpa" : "2.6" ,
              "subjects" :["ML" , "Image" , "sql" ,"python" ] ,
              "friends" :{"abo" , "abdo"},
              "countrys" :("Japan" , "Egypt") 
            }            
}
print(students)
print(students["student1"]["name"])
print(students["student2"]["gpa"])
print(students.get("student2").get("subjects"))
print(students["student1"]["countrys"][0])
print(students["student1"]["friends"])
print(students["student2"]["countrys"])
students["student1"]["gpa"] = "3.5"
print(students.get("student1").get("gpa"))
students["student1"]["subjects"].append("Statistics")
print(students["student1"]["subjects"])
students["student2"]["friends"].add("Emad")
print(students["student2"]["friends"])

for student in students:
    print(students[student]["name"])
    print(students[student]["age"])
    print(students[student]["gpa"])
    print(students[student]["subjects"])
    print(students[student]["friends"])
    print(students[student]["countrys"])

for student, info in students.items():
    print(info["name"])
    print(info["gpa"])

for  info in students.items():
    print(info[1]["name"])
    for subject in info[1]["subjects"]:
        print(subject)


products = {
    "laptop": {"price": 25000, "stock": 5},
    "phone": {"price": 15000, "stock": 10},
    "tablet": {"price": 8000, "stock": 3}
}
print(products.get("laptop").get("price"))
products["phone"]["price"] = 17000
print(products.get("phone"))
products.update({"keyboard":{"price": 1200 , "stock": 8}})

for product in products:
    print(f"{product} : {products[product]['price']} , {products[product]['stock']}")

for product, info in products.items():
    print(product)

    for key, value in info.items():
        print(f"{key} : {value}")

    print()