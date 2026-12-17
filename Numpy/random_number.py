import numpy as np
print(np.random.rand(10))

print(np.random.randint(1,50,(3,3)))

print(np.random.randn(5))

arr = np.array([10,20,30,40,50,60])
print(np.random.choice(arr,3,replace=False))

arr1 = np.array([1,2,3,4,5,6,7,8])
np.random.shuffle(arr1)
print(arr1)

np.random.seed(42)
print(np.random.randint(1,100,5))