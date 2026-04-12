import torch
import numpy as np
import matplotlib.pyplot as plt
from torch.utils.data import TensorDataset, DataLoader
from torch import nn, optim
from sklearn.datasets import make_regression
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
def create_dataset():
    x,y,coef=make_regression(n_samples=100,n_features=1,noise=10
                             ,coef=True,bias=14.5,random_state=0)
    return torch.tensor(x,dtype=torch.float32),torch.tensor(y,dtype=torch.float32),coef
def train_model(x,y,coef):
    dataset = TensorDataset(x,y)
    dataloader = DataLoader(dataset,batch_size=16,shuffle=True)
    model=nn.Linear(1,1)
    criterion = nn.MSELoss()
    optimizer = optim.NAdam(model.parameters(),lr=0.05)
    epochs,loss_list,total_loss,total_samples=1000,[],0.0,0
    for epoch in range(epochs):
        for train_x,train_y in dataloader:
            y_pred=model(train_x)
            loss=criterion(y_pred,train_y.reshape(-1,1))
            total_loss+=loss.item()
            total_samples+=1
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
        loss_list.append(total_loss/total_samples)
        print(f'轮数：{epoch+1},平均损失值：{total_loss/total_samples}')
    print(f'{epochs}轮的平均损失：{loss_list}')
    print(f'{model.weight.item()}   {model.bias.item()}')

    plt.plot(range(epochs),loss_list)
    plt.title("损失率曲线变化图")
    plt.legend()
    plt.grid()
    plt.show()

    plt.scatter(x,y)
    y_pred=torch.tensor(data=[model.weight.item()*v+model.bias.item() for v in x])
    y_true=torch.tensor(data=[coef*v.item()+14.5 for v in x])
    plt.plot(x,y_true,color='red')
    plt.plot(x,y_pred,color='blue')
    plt.legend()
    plt.grid()
    plt.show()
    print(optimizer)
if __name__ == '__main__':
    x,y,coef=create_dataset()
    train_model(x,y,coef)

