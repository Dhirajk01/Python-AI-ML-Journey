marks = [90,80,76.4,45]
print(marks)
print(type(marks))
print(len(marks))


#Lists method 
# list=[2,1,3]
list = ['a','d','c','b']
print(list)

# list.append(4)  # add at last
# print(list)

list.sort()  #sort in asc
print(list)

list.sort(reverse=True) #sort in desc
print(list)

list.reverse()  #reverse list
print(list)

list.insert(3,40)  #insert at index
print(list)

list.remove('a')
print(list)

list.pop(3)
print(list)


# QUES- WAP to ask the user to enter of their 3 favorite movies and store them in  list
name1 = input("name 1 :")
name2 = input("name 2 :")
name3 = input("name 3 :")
namelist = [name1,name2,name3]
print(namelist)


# QUES- WAP to check palindrome
list1 = [1,2,3,4]
copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1):
    print("palindrome")
else:
    print("not a palindrome")    