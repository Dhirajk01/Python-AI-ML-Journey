import numpy as np
arr = np.array([10,20,30])
arr1 = np.array([2,4,6])

print(arr+arr1)   #add both array
print(arr*arr1)   #multiply both array element wise

print(np.sqrt(arr))  # sq root of arr

print("sum is ",np.sum(arr) ,"max ele ",np.max(arr),"min is ",np.min(arr),"mean is ",np.mean(arr))

arr2 = np.array([
    [1,2,3],
    [4,5,6]
])
print(np.sum(arr2,axis = 0))
print(np.sum(arr2,axis = 1))


# RESHAPING AND ARRAY MANIPULATION
arr3 = np.array([1,2,3,4,5,6,7,8,9,10,11,12])

new_arr = arr3.reshape(3,4)
print(new_arr)

new_arr1 = arr3.reshape(4,3)
print(new_arr1)

print(np.reshape(arr3,(2,-1)))

arr_2d = np.array([
    [1,2,3,4,5,6],
    [7,8,9,0,1,2]])

new_arr2 = arr_2d.flatten()
print(new_arr2)

arr_2d1 = np.array([
    [1,2,3,4,5,6],
    [7,8,9,0,1,2]])
print(arr_2d1.T)

new_arr3 = np.resize(arr_2d1,(3,5))
print(new_arr3)