import  numpy as np  

# 2 array   ----> month  sales   ----> print  highest value  of the  sales and  index number . 

"""
month = np.array(['jan','feb','mar','apr','may','jun'])
sales =np.array([1000,800,500,600,900,200])

print("total sales  : ",np.sum(sales)) 
print("highest sales :",sales.max()) 
print("index number  : ",np.argmax(sales))
print(" highest sales month :",month[np.argmax(sales)]) 
"""
# loadtxt : 

csv_file  =np.loadtxt("lib/numpy/student_marks (2).csv",
                      delimiter=",",
                      dtype=None,
                      skiprows=1,
                      unpack=True) 

print(csv_file) 

print(csv_file[1])
print(csv_file[3])
print(csv_file[2])