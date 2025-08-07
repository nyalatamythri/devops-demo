import numpy as np
marks=np.array([77,68,32,89,56,19,69,22,43,97])
threshold=40
passed=marks>threshold
failed=marks<threshold
print("Passed marks:",marks[passed])
marks[failed]=threshold
print("Marks after modification:",marks)