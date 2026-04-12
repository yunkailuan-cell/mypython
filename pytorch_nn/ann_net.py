import torch
import torch.nn as nn
from torchsummary import summary
class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.f1=nn.Linear(3,3)
        self.f2=nn.Linear(3,2)
        self.out=nn.Linear(2,5)
        nn.init.xavier_normal_(self.f1.weight)
        nn.init.zeros_(self.f1.bias)
        nn.init.kaiming_normal_(self.f2.weight)
        nn.init.zeros_(self.f2.bias)
    def forward(self,x):
        x=torch.sigmoid(self.f1(x))
        x=torch.relu(self.f2(x))
        x=torch.softmax(self.out(x),dim=-1)
        return x
def train():
    net=Net()
    data=torch.randn(size=(5,3,3))
    print(f'data: {data}')
    print(f'data.shape: {data.shape}')
    print(f'data.requires_grad: {data.requires_grad}')
    output = net(data)
    print(f'output: {output}')
    print(f'output.shape: {output.shape}')
    print(f'output.requires_grad: {output.requires_grad}')
    summary(net,(5,3))
if __name__ == '__main__':
    train()