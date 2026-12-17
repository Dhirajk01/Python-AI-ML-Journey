i=0
while i <= 10:     #while loop
    print("dhiraj", i)
    i=i+1
   


list = [10,20,30,40,50,60]
i=0
while i < len(list) :
    print(list[i])
    i=i+1

str = "Dhiraj kumar"
i=0
while i < len(str) :
    print(str[i])
    i=i+1    

j=0
while j <= 10 :
     
    if(j == 4) :
        j=j+1
        continue       

    if(j == 8) :
        break

    print(j) 
    j=j+1 


nums = [100,200,300,400]

for i in nums :
    print(i)
   
for i in range(1,11,2):
    print(i)    

str2 = "DHIRAJ KUMAR"

for i in str2 :
    if i=="k":
        print("index found:",i)
        break
    print(i)    

tup = (1,4,9,16,25,36,49,64,81,100)
x = 49
for idx in tup :
      if(idx == x) :
           print("x is found")
           break
else:  
    print("x not found")    


# print multiplication of 22
for i in range(1,11) :
    print(22*i)    

# count 10 to 1
for i in range(10,0,-1) :
    print(i)    

# print square
for i in range(4):
    for i in range(4):
        print(" * ", end = " ")
    print(" * ")   


# print traingle
for i in range(1,6):
    for j in range(i):
        print("*",end =" ")
    print()