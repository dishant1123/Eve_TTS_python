import numpy as np 

"""task :3 using  np.arange()  create the array  (5,6)
input  : 
1 2 3 4 5  ------->2 
6 7 8 9 10  ------> 8 
11 12 13 14 15 -----> 14 
16 17 18 19 20 ------> 20 
21 22 23 24 25
26 27 28 29 30	
"""

"""arr =np.arange(1,31).reshape(6,5) 
print(arr)
print(arr[[0,1,2,3],[1,2,3,4]])
"""

# sum ,min , max, argmin argmax , sort  : 

"""arr =np.array([
    [-1,2,3],
    [4,-5,6],
    [7,8,90]
])
print(arr)
print(arr.sum())
print(arr.sum(axis=0))  
print(arr.sum(axis=1))  

print(arr.min())
print(arr.min(axis=0))
print(arr.min(axis=1))

print(arr.max()) # 90
print(arr.max(axis=0)) # 3 6 90
print(arr.max(axis=1))  # 7 8 90  

# argmin   : return  the  index number of the min value . 
print(arr.argmin())# 4
print(arr.argmin(axis=0)) # 0 1  0
print(arr.argmin(axis=1)) # 0 1 0 

print(arr.argmax()) # 
print(arr.argmax(axis=0)) # 
print(arr.argmax(axis=1))  #

print(arr.sort()) # sort the array -----> why  none  ,argsort ,

"""
# airthematic  operator  : + - * / % // 

"""
arr=np.array([
    [1,2,3],
    [7,8,9],
    [12,45,67]
]) 
print(arr)
print(arr+10)
print(arr-10)
print(arr*10)  # note : its  not a matrix  multiplication. 
print(arr/10)
print(arr%10)  # 1%10  2 % 10 
print(arr//10)
"""

# matrix mulplication  methods : matmul ,dot ,@ 

"""a=np.array([
    [1,2],
    [3,6]
])
b=np.array([
    [3,9],
    [6,2]
])
print("a original  array  : \n",a)
print("b original  array  : \n",b)

matrix_mauti = np.matmul(a,b)
matrix_mauti2 = np.dot(a,b)
matrix_mauti3 = a@b
print("matmul  : \n",matrix_mauti)
print("dot  : \n",matrix_mauti2)
print("@  : \n",matrix_mauti3)
"""

# stats function  : mean  median mode  

arr=np.array([
    [1,2,3],
    [7,-8,12],
    [12,45,67]
]) 

print(arr)
print(np.mean(arr))
print(np.median(arr))
# print(np.mod(arr))
print(np.var(arr))
print(np.std(arr))

from scipy import stats
# print(stats.mode(arr))[0]   -----> verify  

# next session  : lin alg , ravel  flatten  ,loadtxt , genfromtxt ,picture  

