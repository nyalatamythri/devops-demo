import numpy as np
array=np.arange(10,100,10).reshape(3,3)
col_mean=np.mean(array,axis=0)
normalised=array-col_mean
print(array)
print(normalised)