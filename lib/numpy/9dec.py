import numpy as np  
import random  

# using random : 

"""
arr =np.random.random(12).reshape(3,4)  # 3 row  4 col
arr=np.random.randint(low =-10,high= 11,size =18).reshape(6,3)  # 3 row  4 col
arr=np.random.randn(16).reshape(4,4)  # 3 row  4 col
arr=np.random.choice([1,2,3,4,5,6,7,8,9,10],size=6).reshape(3,2)  # 3 row  4 col

print(arr)  
"""

# zero  one full full_like  identity eye tranpose T linespace empty 

"""arr =np.zeros(10).reshape(2,5)
arr =np.ones(10,dtype=int).reshape(2,5) 

arr =np.full(fill_value=5,shape=(3,4))

arr2 = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
arr3 =np.full_like(arr2,
                   fill_value=10,
                   dtype=int)
print(arr3)

arr3 = np.identity(4,dtype=int)
arr3 =np.eye(4,
             4,
             k=1,
             dtype=int)
print(arr3) 

arr2 = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
print("original array  :\n ",arr2) 
print("transpose  array  :\n ",arr2.T)
result =np.transpose(arr2)
print(result)

a = np.ones((1,2,3))
print("original  output : \n ",a)
result =np.transpose(a, (1, 0, 2)).shape
# result =np.transpose(a, (1, 0, 2))

print(result)

r = np.empty((3,4))
print(r)
"""
# linespace : 

arr4 =np.linspace(1,12,3)  # formula  : end -start /step-1 
print(arr4)