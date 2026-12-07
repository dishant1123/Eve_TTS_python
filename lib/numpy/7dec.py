# list  : 
"""
multiple data type store in to the list . 
mutable  

ex : 
    l1 =["ram" , ...... , "ravan"] -----> 10000  name  store in to the list 

    explaination : 
        1. difficult  to manage 
        2. time ---> high 
        3. store ----> high 
        4. not  easily  access . 
l3 = [1,2,3,4,5]
l1=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]    
output  : 
1 2 3
4 5 6
7 8 9 

numpy : pip install numpy 

use  : 
1. matrix multiplication  
2. array   ----> 1d 2d 3d 4d ..... 
3. data  -----> hemogenous  data  store  in to the array
4. easily  access and  manage with  compare to the list . 
5. fast 
6. low  storage 

"""
import numpy as np 

# create  array  1d :
"""arr =np.array([1,34,56,78,90,23,900]) 
print(arr)
print(type(arr))

arr1=np.array([12.56,89,56,34.78,90.78,11])
print(arr1)

arr2=np.array(["jyot","yaksh","priyanka","meghpreet",23,45])
print(arr2)

arr3=np.array([12+7j,56+9j,89+6j,78+5j])
print(arr3)
"""

# 2d  and 3d array : 

"""
arr =np.array([
[1,2,3],
[4,5,6],
[7,8,9]
])
print(arr)

arr1 =np.array([
[
    [1,2],
    [3,4]
]
])
print(arr1)
"""

# array attributes  : 
"""arr =np.array([
[1,2,3],
[4,5,6],
[7,8,9]
])

print(arr)
print(arr.ndim)  # number of  dimension 
print(arr.shape)  # shape : number  of row  and  column
print(arr.size)  # size : total  element in array 
print(arr.dtype)  # data type
print(arr.itemsize)  # size of  each  element  in the array
"""

#using range ,reshape  : 

# arr=np.arange(1,10)  # 3 ----> start stop  step  
# print(arr)

# arr1=np.arange(1,10,2)  # 3 ----> start stop  step  
# print(arr1)

# arr3= np.array([
#     [1],
#     [3],
#     [5]
# ])
# print(arr3.shape)

arr2=np.arange(1,10,3)  # 3 ----> start stop  step  
print(arr2)
print(arr2.ndim)  # 1 d 
print(arr2.shape)  # [1  4  7 ]   ----> row  *  col  ----> 

arr3 =np.arange(1,33).reshape(8,4)
print(arr3)

arr4 =np.arange(1,33).reshape(8,2,2)  # ----> row .col
print(arr4)

arr5 =np.arange(1,33).reshape(2,2,2,4) # ----> row .col
print(arr5)

arr6 =np.arange(1,21,dtype=float)
print(arr6)