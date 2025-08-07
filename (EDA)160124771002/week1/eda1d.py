import numpy as np
arr=np.arange(10,21)
arr_1d=np.arange(12)
arr_2d=arr_1d.reshape(3,4)
l1=[
    [[1,2],[3,4],[5,6]],
    [[7,8],[9,10],[10,11]]
]
arr_3d=np.array(l1)
print("dim of arr:",arr.ndim)
print("shape of arr:",arr.shape)
print("dim of arr_2d:",arr_2d.ndim)
print("shape of arr_2d:",arr_2d.shape)
print("dim of arr_3d:",arr_3d.ndim)
print("shape of arr_3d:",arr_3d.shape)