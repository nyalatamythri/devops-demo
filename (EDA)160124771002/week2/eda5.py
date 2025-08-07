import numpy as np
marks = np.array([
    [80, 85, 78, 92],  # A
    [65, 70, 68, 74],  # B
    [90, 88, 95, 91],  # C
    [55, 60, 58, 63]   # D
])
# Rows: A, B, C, D
# Columns: Maths, Physics, CS, English
arr1=np.array(marks[[2,0,3],:])
arr2=(marks[[2,0,3]][:,[0,2,1]])
arr3=marks[[0,1,2],[2,3,0]]
arr4=marks[[0,1,2],[2,3,0]]
print(arr1)
print(arr2)
print(arr3)
print(arr4)
