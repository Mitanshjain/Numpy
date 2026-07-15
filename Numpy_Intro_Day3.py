# Using Linspace and reshape
import numpy as np
a = np.linspace(10,20,6,dtype=int).reshape(3,2)
print(a)


b = np.arange(1,13).reshape(3,4)
print(b)


# -----------------------------------------------------------Previous------------------------------------------------------------------------
a = np.array([1,2,3,4,5])
# Accessing the elements using the indices of the array is known indexing
# 0-Based indexing -> it the index should starts from 0
# array_name [index]

print("Element on this Index :",a[3])
print("Lenght of the elemets :",len(a))
print("Accessing the last element of array :",a[5-1])
print("Accessing the last element of array :",a[-1]) # This is also way to access the last element.


# You have to print the numbers of array using the negative indexing [1,2,3,4,5]
# for i in range(-5, 0):
#     print(a[i])

# We just want to print in reverse order
# for i in range(1,len(a)+1):
#     print(a[-i])



# Slicing 
# [1,2,3,4,5] -> [2,3,4]
a = [1,2,3,4,5]
# print(a[1])
# print(a[2])
# print(a[3])

# Slicing is used to find or extract the subarray from the given array
# array_name [Start_idx, End_idx, Step]
# By default the starting idx is 0
# by default the ending indexing len(array) - 1
# Step by default = 1

print(a [0:5:2])


# Generate an array using the arange function from 1, 100, using 3 steps print all the elements of the array
F = np.arange(1,100,3)
print(F)



array = np. array( [1,2,3,4,5])

# Using slicing reversing the array
print("Reverse by using slicing:",array [: :- 1])


matrix = np.arange(1,13).reshape(3,4)
print(matrix)
print("0th index :",matrix[0])
print("1st index :",matrix[1])
print("2nd index :",matrix[2])

print("Accessing first element of 0th index :",matrix[0][0])

