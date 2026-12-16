import  numpy  as np 

# flatten ,ravel: convert 2d array to 1d array

"""arr =np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
flatten_array = arr.flatten()
# arr[2:4] =99 
flatten_array[2]=100
print("original array :\n",arr)
print("flatten array :",flatten_array)
"""
# ravel :
"""
arr =np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

ravel_array = arr.ravel()
# arr[2:4] =99
ravel_array[2]=900
print("original array :\n",arr)
print("ravel array :",ravel_array)
"""
# view ,copy  : 

"""
l1 =[1,2,3,4,5]

l2=l1   # view : memory  share  
l1[2]=900
print(l1)  # [1,2,900,4,5]  
print(l2)   # [1,2,3,4,5]   [1,2,900,4,5]

l1 =[1,2,3,4,5]

l2=l1.copy()   # copy : memory not share 
l1[2]=1000
print(l1) # [1,2,1000,4,5]  [1,2,3,4,5]     
print(l2) # [1,2,3,4,5]  [1,2,1000,4,5]  
"""

# hstack ,v stack , d stack :
"""
arr =np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

result = np.hstack(arr)
print("original  array : \n",arr)
print("hstack result : \n  ",result)
"""
# hw  : what is  difference  between faltten and  hstck ?? 

arr =np.array([1,2,3,4,5,6,7,8,9])

result = np.vstack(arr)
print("original  array : \n",arr)
print("vstack result : \n  ",result)
print(result.shape)

