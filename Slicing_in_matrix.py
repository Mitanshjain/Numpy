# Slicing in matrix
import numpy as np
matrix = np.arange(1,13).reshape(3,4)
print(matrix)
print("This is the 0th index :",matrix[0])
print("This is the 1st index :",matrix[1])
print("This is the 2th index :",matrix[2])

# Now you need to extract each element 
print("First element of matrix :",matrix[0][0])
print("second element of matrix :",matrix[0][1])
print("Third element of matrix :",matrix[0][2])
print("fourth element of matrix :",matrix[0][3])

print("First element of matrix :",matrix[1][0])


# If we wants to extract first column with 1,5,9
print("First column elements :",matrix[:,0])
print("second column elements :",matrix[:,1])
print("tird column elements :",matrix[:,2])
print("fourth column elements :",matrix[:,3])

print(matrix[0,:])

# For specific element extraction
print(matrix[1][1])


# In matrix slicing we use the slicing the extract the sub matrix
# matrix_name[slicing_row, slicing_col]



# Finding the first two columns of the matrix
# matrix[:] -> it will access whole rows
# matrix[:, 0:2] -> this will give the first two columns
# If we want to extract two column then 
print("Extracting two columns:",matrix[:,0:2])

# Wants to extract last two elements from the matric for 2X2
print(matrix[:])
print("This is how we extract the last two elements 7,8, 11,12",matrix[1:,2:])



# Selecting random numbers in given range 
# In numpy the random module is used to generate the random numbers
# randint -> It generate an array in given range, into which we can give number of elemnts.
# into this the start is inclusive
# End is exclusive
print("Print random number from 1 to 10 :",np.random.randint(1,10,1))


# We can also set the fix random numbers also by using seed function.
print(np.random.seed(32))  # We can also fix the random values elements
print(np.random.randint(1,10,10))

# Using of rand()
# np. random. rand is used to generate the values between 0 to 1.
# into this function or method we pass the numbers or elements which we want to generate
print("It gives two random values:",np.random.rand(2))



s = np.array([1,2,3,4])
print(s)
print(np.mean(s))


n = np.random.randint(1,10,50)
print(np.median(n))


# flatten() :- flatten() converts a multi-dimensional array into a 1D array .
a = np.array([[1, 2, 3],
              [4, 5, 6]])

b = a.flatten()
print("After flatten:",b)

# generate a mtrix using the random module randint, last columns

w = np.random.randint(1,13,12).reshape(3,4)
print(w[:,3:4])


# Difference between the flatten and ravel:-
# flatten():- creates a copy of the original matrix into the array. Whenever we change any value of the new array it would not affect on the original.
# Ravel() :- creates a views of original matrix and into the whenever we change into the new array it. will effect the orginal matrix.

a = np.array([[1, 2, 3],
              [4, 5, 6]])

b = a.ravel()
print("This is ravel:",b) # It is also work as same but it makes impact on original.


# Demonstration for ravel:-

q = np.array([[1,2],[3,4]])

b = q.ravel()
b[0] = 100
print("This is ravel that was updated in original :",q)