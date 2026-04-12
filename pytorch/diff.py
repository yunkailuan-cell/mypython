import numpy as np
import torch
def diff():
    w=torch.tensor(data=10,requires_grad=True,dtype=torch.float64)
    loss=w**4
    loss.backward(retain_graph=True)
    print(w.data)
    print(w.grad)
    print(w.detach().numpy())
    w.grad.zero_()
    loss.backward()
    print(w.grad)
def loss():
    w=torch.tensor(data=-0.42630275100686267,requires_grad=True,dtype=torch.float64)
    loss=w**2+torch.exp(2*w)
    for i in range(1,50000):
        if(w.grad is not None):
            w.grad.zero_()
        loss.backward()
        w.data=w.data-0.5*w.grad
        loss=w**2+torch.exp(2*w)
        print(loss.data)
        print(f"更新后的权重：{w.item()}")
        print(f"梯度：{w.grad.item()}")
def loss2():
    x=torch.ones(2,5)
    y=torch.zeros(2,3)
    w=torch.randn(5,3,requires_grad=True)
    b=torch.randn(3, requires_grad=True)
    z=torch.matmul(x,w)+b
    loss=torch.nn.MSELoss()
    Loss=loss(z,y)
    Loss.backward()
    print(w.grad)
    print(b.grad)
if __name__=='__main__':
    loss2()