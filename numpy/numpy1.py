import numpy as np
#多维性
def demi():
  arr=np.array(5)
  print(arr)
  print(arr.ndim)
  print(arr.shape)
  arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15])
  print(arr)
  print(arr.ndim)
  print(arr.shape)
  arr=np.array([[1,2,3],[4,5,6],[7,8,9]])
  print(arr)
  print(arr.ndim)
  print(arr.shape)
  print(arr.size)
  print(arr.T)
#同质性（不同数据类型）
def type():
   arr=np.array([1,'sh'])
   print(arr)
   print(arr.ndim)
   print(arr.shape)
   print(arr.dtype)
   arr=np.array([1,0.3])
   print(arr.dtype)
def hs():
    a=np.array([[1,2,3],[4,5,6],[7,8,9]])
    print(np.concat([a,a],axis=1))
if __name__ == '__main__':
   hs()

