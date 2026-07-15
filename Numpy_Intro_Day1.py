import numpy as np

list = [1.0,2,3,4]
arr = []
for i in list:
    arr.append(int(i))
print(arr)

# for i in list:
#     print(type(i))
#     print(type(list))


# 1D Array
a = np.array([1,2,3])
print(type(a))


# 2D Array
b = np.array([[1,2],[3,4]])
print(b)
# By using ndim we can came to know that what dimension of our array
print(b.ndim)



# Intializing arrays with zeros using np.zeros()
a = np.zeros((4,5))   # np.zeros((row,column))
print(a)

print(a.ndim)



# Intializing arrays with ones using np.ones()
z = np.ones((4,5))
print(z)
print(z.ndim)
print(z.dtype)  # Just for getting the data type of z.



y = np.ones((4,5),dtype=int)   # Also we can set data type by default.  
print(y)
print(y.ndim)
print(y.dtype)

# This is for identity matrix 
f = np.eye((3),dtype = int)
print(f)



# np.arange() works much like Python's built-in range(), but it returns a NumPy array. You can specify a
# start, stop (exclusive), and step value.

# Arange function create an array in range (start, end, step) -> exclusive

j = np.arange(1,11)
print("This is J:",j)

E = np.arange(1,11,2)  # (Start,End,Step Size)
print(E)


W = np.arange(1,13).reshape(3,4)  # .reshape(row,column)
print(W)



# Linspace :- np.linspace() is a NumPy function used to create an array of evenly spaced numbers between a starting value and an ending value.
# Linspace is inclusive as we know that arange is exclusive that didnt include but the linspace include end value.
import numpy as np
arr2 = np.linspace(0,10,5)
print(arr2)


# Specifying Data Types (dtype) during Array Creation

# NumPy arrays are homogeneous, meaning all elements must be of the same data type. You can explicitly set the
# dtype when creating an array, which affects memory usage and precision.

# Usually we write like this 
q = np.ones((3,4))
print(q)
print(type(q))
# This is without using dtype this will give 

# It willl convert it to integer type
r = np.ones((3,4),dtype = int)
print(r)
print(type(r))


# We can also covert it into string
t = np.ones((3,4),dtype = str)
print(t)



u = np. linspace(10, 20, 12).reshape(3, 4)

i = np. linspace(30,40, 12).reshape(3,4)

# a -> +1
print(u + 1) # it adds one to every elemant of array.


c = np.array( [1,2,3,4])
print(c ** 2)