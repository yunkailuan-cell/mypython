import torch
import numpy as np
def torch_tensor():
    t1=torch.FloatTensor([1,2,3,4,5,6])
    print(f't1 : {t1},type: {type(t1)}')
    data=[[1,2,3],[4,5,6],[7,8,9]]
    t2=torch.tensor(data)
    print(f't2 : {t2},type: {type(t2)}')
    data=np.random.randint(0,10,(3,4))
    t3=torch.tensor(data,dtype=torch.float)
    print(f't3 : {t3},type: {type(t3)}')
    t4=torch.ones(3,4)
    print(f't4 : {t4},type: {type(t4)}')
    t5=torch.full((3,4),5)
    print(f't5 : {t5},type: {type(t5)}')
    t6=torch.full_like(t5,51)
    print(f't6 : {t6},type: {type(t6)}')
def torch_linspace():
    t1=torch.arange(0,10,1)
    print(f't1 : {t1},type: {type(t1)}')
    t2=torch.linspace(0,10,10)
    print(f't2 : {t2},type: {type(t2)}')
def random_tensor():
    torch.manual_seed(30)
    t1=torch.rand(size=(3,4))
    print(f't1 : {t1},type: {type(t1)}')
    t2=torch.randn(size=(3,4))
    print(f't2 : {t2},type: {type(t2)}')
    t3=torch.randint(low=0,high=10,size=(3,4))
    print(f't3 : {t3},type: {type(t3)}')
def type_of_tensor():
    t1=torch.tensor([1,2,3,4,5,6])
    print(f't1 : {t1},type: {type(t1)},dtype: {t1.dtype})')
    t2=t1.type(torch.float64)
    print(f't2 : {t2},type: {type(t2)},dtype: {t2.dtype})')
def torch_to_numpy():
    t1=torch.tensor([1,2,3,4,5,6]).numpy()
    print(f't1 : {t1},type: {type(t1)}')
    t2=np.zeros((3,4))
    t3=torch.from_numpy(t2)#共享内存
    print(f't3 : {t3},type: {type(t3)}')
    t2[0][0]=1
    print(f't2 : {t3},type: {type(t3)}')
    data=torch.tensor([30,])
    print(f't2 : {data},type: {type(data)}')
    print(data.item())
    data=torch.tensor(30)
    print(f't2 : {data},type: {type(data)}')
    print(data.item())
def operator():
    t1=torch.tensor([[1,2,3,4,5,6],[7,8,9,10,11,12]])
    print(t1//2)
    print(t1*torch.tensor([1,2,3,4,5,6]))
    t2=torch.tensor([[1,2],[3,4]])
    print(t2.matmul(t2))
    print(t2.mean(dim=1,dtype=torch.float64))
def index_operation():
    torch.manual_seed(30)
    t1=torch.randint(0,10,(2,2,2))
    print(f't1 : {t1},type: {type(t1)}')
    print(t1[1::2,0::2])
    t2=torch.tensor([[1,2,3],[4,5,6],[7,8,9]])
    print(t2[t2[:,1]>3])
if __name__ == '__main__':
    index_operation()