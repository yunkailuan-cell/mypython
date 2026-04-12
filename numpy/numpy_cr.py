import numpy as np
def aa():
    x = np.arange(0, 12, 1).reshape(4, 3)
    print('我们的数组是：')
    print(x)
    rows = [[0, 0], [3, 3]]
    cols = [[0, 2], [0, 2]]
    y = x[rows, cols]
    print('这个数组的四个角元素是：')
    print(y)
    s = slice(1, 3, 1)
    print((np.arange(0, 12, 1))[s])
    print([x > 5])
    print(x[:, 1:3])
z=np.array([[[1,2,3],[4,5,6],[7,8,9]],[[10,11,12],[13,14,15],[16,17,18]],[[19,20,21],[22,23,24],[25,26,27]]])
