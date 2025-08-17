import numpy as np
import matplotlib.pyplot as plt
arrnp = np.array([['a',2,3],['b',5,6],['a',2,3],[4,5,6],[1,2,3],[4,5,6],[1,2,3],[4,5,6],[1,2,3],[4,5,6],[1,2,3],[4,5,6]])
print(arrnp[1,2])
group_a =  arrnp[arrnp[:,2] == 3]
print(group_a)
group_b =  arrnp[arrnp[:,2] == 6]
print(group_b)
# arrnp2 = np.arange(27)                 # Phải tạo đúng số phần tử
# reshaped = arrnp2.reshape((3,3,3))     # Gán lại
# print(reshaped)
# arrnp = np.array(arr)
# print(arrnp)
# print(arrnp)
# print(arrnp.T)
a = np.array([1, 2, 3, 4])
b= a.reshape(2,2)
# df['Gấp đôi tuổi'] = np.where(df['Tuổi'] > 22, df['Tuổi']*2, df['Tuổi'])



