# Numpy_Indexing_Fancy_index.py

# Fancy indexing means using an array (or list) of indices to select multiple, specific elements from a NumPy array — all at once, without loops.

import numpy as np

arr = np.random.randint(1,11,10)
# Fancy indexing - pass a list of indices
result = arr[[0,2,4]]
print(arr)
print(result)


# View :- Its also change in original.

# View is a method which copies the refrence of the original object or arr. whenever we want to change anything into the duplicate array
# then it would effect on the original array

a = np.arange(1,11)
print("This is our original array :",a)
view_arr = a.view()
view_arr[0] = 100
print("After making the view:",view_arr)
print("Its affect on original also:",a)


# copy :- This copy() method is used to copy the object and create actual same object at diffrent location.
# Into this the original object is not affected when we change the copied duplicated array.
copy_arr = a.copy()
print("Created a Copy of a ",copy_arr)

copy_arr[1] = 20
print("After update:",copy_arr)
print("Not impacted on original:",a)


# Where condition in numpy
# The numpy.where() function is a powerful tool for conditional selection and replacement of elements within NumPy arrays.
# It gives only indices.
a = np.arange(1,11)
print(a)
c = np.where(a < 5)
print(c)

# Another example 
s = np.arange (20,41)
# Np.where function or method is used to find the indices on the basis of
# some conditions
np.where(s > 25, 'High', 'Low' )



# What is Stacking in NumPy?
# Stacking means joining two or more arrays together to form a new, bigger array. NumPy gives you two main directions to do this:-
# vertically (stacking rows on top of each other)
# horizontally (stacking columns side by side).

# Vertical Stacking — np.vstack()

x = np.array([1,2,3])
y = np.array([4,5,6])

result1 = np.vstack((x,y))
print("This is vertical stacking",result1)


# horizontal Stacking — np.vstack()
d = np.array([7,8,9])
f = np.array([10,11,12])
result2 = np.hstack((d,f))
print("this is horizontal stacking",result2)

# Take an array ranging between 10 to 35
# 18 < child
# 18 > adult

age = np.arange(10,35)
print(age)
g = np.where(age < 18,'Child','Adult')
print(g)



