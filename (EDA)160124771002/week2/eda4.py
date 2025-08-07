import numpy as np
companies = np.array(['TCS', 'Infosys', 'Wipro', 'HCL', 'TechM'])
change_pct = np.array([2.5, -1.2, 0.0, 3.1, -0.7])
gain=change_pct>0
print("Companies with gain:",companies[gain])
