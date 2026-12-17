info = {
    "name" : "Dhiraj Kumar",
    "Branch" : "MCA",
    "Schlor" : 25204031139,
    "Department" : "MBC",
    "Age" : 24
}

print(info["name"])
print(info["Schlor"])
print(info["Age"])
print(info)

#Nested Dictonary
student = {
    "name" : "abhay kodape",
    "subjects" : {
        "IOT" : 90,
        "DBMS" :95,
        "OS" :88
    }
}

print(student)
print(student["subjects"])
print(student["subjects"]["IOT"])
# print(student.values())