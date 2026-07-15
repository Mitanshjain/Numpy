# 1. Create a 1D NumPy array containing numbers from 5 to 50 with a step of 5.
import numpy as np
n = np.arange(5,51,5)
print(n)


# 2. Create a 2D array of shape (4, 3) filled with ones.
import numpy as np
m = np.ones((4,3),dtype=int)
print(m)

# 3. Create an array of 6 equally spaced values between 0 and 1.
import numpy as np
f = np.linspace(0,1,6)
print(f)

# 4. Create a 3×3 identity matrix.
import numpy as np
s = np.eye((3),dtype=int)
print(s)

# 5. Find the shape, size, number of dimensions, and data type of a given array.
list3 = [[1,2,3],[4,5,6],[7,8,9]]
arr = np.array(list3)
print("Shape of array:",arr.shape)
print("Size of array:",arr.size)
print("Dimension of array:",arr.ndim)
print("data type of array:",arr.dtype)


# 6. Convert the Python list [10, 20, 30, 40, 50] into a NumPy array.
list = [10,20,30,40,50]
arr = np.array(list)
print("This is the list:",list)
print("This is the array:",arr)
# Also check type 
print("Type of list:",type(list))
print("Type of array:",type(arr))


# 7. Reshape a 1D array of 16 elements into a 4×4 matrix.
g = np.arange(1,17).reshape(4,4)
print(g)

# 8. Flatten a 2D array into 1D using both flatten() and ravel(). Observe the difference.
a = np.arange(1,17).reshape(4,4)
b = a.flatten()
print(a)
print(b)
b[0] = 100
print("After update:",b)
print("After uupdate of b:",a) # Not change in a.

# It makes a copy but when we chnage in copy that time its not changes in original.


w = np.arange(1,17).reshape(4,4)
q = w.ravel()
print(w)
print(q)
q[0] = 200
print("After update:",w)
print("After update of q:",q) # Now you can see in original and copy both there is changes after update

