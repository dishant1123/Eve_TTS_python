import  numpy as np  

# slicing  1 d  , 2 d  : 
"""
index number start with  : 0 
positive  index : 0,1,2,3,4, ------> l to  r 
negative  index : -1 ,-2,-3  ------> r to  l 
"""

"""arr=np.array([10,2,33,14,55,66,77,18,19,10,11,12])

print(arr)
print(arr[2:6])
print(arr[0:8:4])
print(arr[-9 : -5])
print(arr[-1 : -9 : -1])
print(arr[ : : -1])
"""

# 2 d array  slicing  : 
arr =np.array([
    [1,2,3,4,5],
    [6,7,8,9,10],
    [11,12,13,14,15],
    [16,17,18,19,20],
    [21,22,23,24,25]
])
"""
1 2 3 4 5     -------> 1 st  row  0 
6 7 8 9 10     ------> 2 nd  row  1
11 12 13 14 15 -------> 3 rd  row  2
16 17 18 19 20 --------> 4 th  row  3
21 22 23 24 25 ------- >5 th row  4
"""
# print(arr[0]) 
# print(arr[0,0])  
# print(arr[ :,0])
# print(arr[2:5,3:5])
# print(arr[1:5:2 ,: : -2 ])
# print(arr[ : : -2,0:5:3])
# print(arr[ : : ,-1: -4 :-1])

# arr[2:5] =100  
arr[ 2:5 , 3:5] =99
print(arr)

"""
task :1 Get the following array using intrinsic methods and slicing: using np.ones +slicing 

1 1 1 1 1
1 0 0 0 1
1 0 9 0 1
1 0 0 0 1
1 1 1 1 1 

np.ones((5,5)) ---->   

task :2 array shown below using advanced indexing : using  np.arange + slicing 

1 2 3 4 5
6 7 8 9 10
11 12 13 14 15
16 17 18 19 20
21 22 23 24 25
26 27 28 29 30	

output  : [[11,12],
	   [16,17]]

task :3 using  np.arange()  create the array  (5,6)
input  : 
1 2 3 4 5
6 7 8 9 10
11 12 13 14 15
16 17 18 19 20
21 22 23 24 25
26 27 28 29 30	

output  :[[2,8,14,20]] 

task :4  using  np.arange()  create the array  (5,6)
1 2 3 4 5
6 7 8 9 10
11 12 13 14 15
16 17 18 19 20
21 22 23 24 25
26 27 28 29 30	

output : [[4,5],
	  [24,25],
	  [29,30]]
	

"""