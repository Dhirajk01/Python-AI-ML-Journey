import numpy as np
arr1 = np.array([10,20,30])
arr2 = np.array([40,50,60])

print(np.concatenate((arr1,arr2)))

print(np.vstack((arr1,arr2)))

print(np.hstack((arr1,arr2)))

arr3 = np.array([
    [1,2],
    [3,4]
])
arr4 = np.array([
    [3,6],
    [7,8]
])

print(np.concatenate((arr3,arr4),axis = 1))

arr5 =np.array([10,20,30,40,50,60])

print(np.split(arr5,3))

arr6 = np.array([
    [1,2,3,4],
    [5,6,7,8]
])

print(np.hsplit(arr6, 2))