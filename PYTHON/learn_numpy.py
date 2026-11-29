import numpy as np

'''arr = np.array([1,2,3,4])
arr = arr * 2

print (arr)
print(type(arr))'''

'''arr = np.array([[['A','B','C'],['A','B','selected_element'],['A','B','C']],
               [['A','B','C'],['A','B','C'],['A','B','C']],
               [['A','B','C'],['A','B','C'],['A','B','C']]])
print(arr.ndim)
print(arr.shape)
print(arr[0][1][2]) # chian indexing
print(arr[0,1,2]) # multi-dimensional indexing'''


'''array = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9],
                  [10,11,12]])'''


'''print(array.dtype)
print(array.shape)
print(array.ndim)
print(type(array))'''

'''#array[start:end:step]
print(array[0:4:2])
#print(aray[rows : columns])
print(array[0:4:2 , 0:3:2])'''


#speacial arrays
'''zero_array = np.zeros((2,2))
print(zero_array)

print("\n")

one_array = np.ones((2,2))
print(one_array)

print("\n")

same_number_array = np.full((2,2),6)
print(same_number_array)'''


'''arr = np.eye(2)
print(arr)'''


arr = np.diag([1,1,1])
print(arr)