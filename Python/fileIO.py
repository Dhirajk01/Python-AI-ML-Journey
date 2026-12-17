# f = open("demo.txt","r")
# data = f.read()
# print(data)
# print(type(data))

# f.close()  


#Question 1 --> 
with open("practice.txt","w") as f:
    f.write("Hi everyone\nwe are learning File I/O\n")
    f.write("using java\nI like programming in java.")


def replace():
    with open("practice.txt","r") as f:
        data = f.read()

    new_data = data.replace("java","python")
    print(new_data)    

    with open("practice.txt","w") as f:
        f.write(new_data)

replace()


def check_for_words():
    words = "learning"
    with open("practice.txt","r") as f:
        data = f.read()

        if data.find(words):
            print("found")
        else:
            print("not found")    

check_for_words()            


count = 0
with open("number.txt","r") as f:
    data = f.read()
    nums = data.split(",")

    for val in nums:
        if(int(val) % 2 ==0):
            count+=1

print(count) 