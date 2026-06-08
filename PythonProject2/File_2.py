import numpy as np



"""

c = np.zeros((5,5))

c[0,:] = 1
c[4,:] = 1
c[:,0] = 1
c[:,4] = 1
c[2,2] = 9



a = np.array([1,2,3,4])
print(a**2)
print("Linear ALgebra")

a = np.ones((2,3))
b = np.full((3,2), 2)
print(a)
print(b)
print(np.matmul(a,b))
"""
f = np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15], [16,17,18,19,20], [21,22,23,24,25], [26,27,28,29,30]])


print(f[[0,4,5],3:5])