import numpy as np
list = [1,2,3,4]
a = np.array(list)
print(a)


# Now creating a array for 1 to 100 of array
list1 = [x for x in range(1,101)]
b = np.array(list1)
print(list1)
print(b.ndim)   # Now check the dimension for the list1 array



list2 = [[1,2,3],[4,5,6],[7,8,9]]
c = np.array(list2)
print(c)
# also we can check the dimension by using the shape function.
list3 = [[1,2,3],[4,5,6],[7,8,9]]
d = np.array(list3).shape  # By using this we get the dimension of the array
print(d)
# print(d.size) by using this d.size we the size of matrix


# Arange
e = np.arange(1,101).reshape(10,10)
print(e)
print(e.size) # It consist of 100 elements

