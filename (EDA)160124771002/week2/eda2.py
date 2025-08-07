import numpy as np
arr=np.arange(8)
print("Original array: ",arr)
slice1=arr[0:7:3].copy()
print("Copied slice: ",slice1)
slice1[2]=77
print("New array after first modification:",arr)
slice2=arr[1:6:2]
print("Uncopied slice:",slice2)
slice2[2]=77
print("New array after second modification:",arr)

