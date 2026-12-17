import numpy as np
arr = np.array([10,20,30,40,50,60,70])
print(arr[arr>30])

even = arr[arr%2==0]
print(even)

print(arr[(arr>20)&(arr<60)])

print(arr[(arr<20) | (arr>50)])

print(np.where(arr>30))

print(np.where(arr>40 , 100 , 0))


## SORTING AND SEARCHING
arr1 = np.array([45,12,89,23,67])
print(np.sort(arr1))

print(np.sort(arr)[::-1])

print(np.argsort(arr1))

print("largest elem idx: ",np.argmax(arr1))
print("smallest elem idx: ",np.argmin(arr1))

arr2 = np.array([
    [10,50,30],
    [90,20,40]
])

print(np.sort(arr2,axis=1))

print(np.sort(arr2,axis=0))


# STATISTICAL FUNCTIONS
arr3 = np.array([12,18,25,30,35,40,50])

print(np.mean(arr3))
print(np.median(arr3))
print(np.min(arr3))
print(np.mix(arr3))

print(np.std(arr3))
print(np.var(arr3))
print(np.percentile(arr3,25))
print(np.percentile(arr3,50))
print(np.percentile(arr3,75))

arr4 = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])
print(np.mean(arr4,axis=0))
print(np.mean(arr4,axis=1))

print(np.sum(arr4,axis = 0))
print(np.sum(arr4,axis = 1))
print(np.min(arr4,axis = 0))
print(np.max(arr4,axis = 1))

