import numpy as np

# arr = np.array([10, 20, 30, 40, 50])

# print("Array:", arr)
# print("Sum:", np.sum(arr))
# print("Average:", np.mean(arr))
# print("Maximum:", np.max(arr))

# print(arr+5)
# print(arr*5)

# 1. Create a NumPy array containing 10, 20, 30, 40, 50.
arr = np.array([10,20,30,40,50])

#  2. Create an array containing 10 zeros.
arr = np.zeros(10)

# 3. Generate numbers from 1 to 20 using arange().
arr = np.arange(1,21)

# 4. Generate 5 equally spaced values between 0 and 100 using linspace().
arr = np.linspace(0,101,5)

# 5. Print the dimensions, shape, size and dtype of an array.
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)

# 6. Multiply every element of an array by 3.
print(arr*3)