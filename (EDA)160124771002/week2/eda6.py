import numpy as np
arr=np.arange(12).reshape(3,4)
print(arr[[2,0,1]])
print(arr[:,[1,0,2]])
print(arr[[2,0,1],[1,0,2]])
