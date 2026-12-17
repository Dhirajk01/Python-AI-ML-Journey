import numpy as np

arr= np.array([10,20,30,40,50,60])

#indexing
print(arr[2])

#Slicing
print(arr[2:4])
print(arr[:3])
print(arr[2:])

arr1 = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])

print(arr1[0,0])
print(arr1[0,:])   #row
print(arr1[:,2])   #column

#practice
print("Practice Question")
ar= np.array([5,10,15,20,25,30])
print(ar[3])
print(ar[4:6])
print(ar[1:4])
print(ar[::-1])
ar[2]=100
print(ar)