import torch
import torch.nn as nn
def dm01():
    y_true=torch.tensor([[0,1,0],[0,0,1],[0,1,0]],dtype=torch.float32)
    y_pred=torch.tensor([[0.3,0.3,0.4],[0.1,0.1,0.8],[0.1,0.89,0.01]],dtype=torch.float32,
                        requires_grad=True)
    criterion=nn.CrossEntropyLoss()
    loss=criterion(y_pred,y_true)
    loss2=(-torch.log(torch.softmax(y_pred,dim=-1))*y_true).sum(dim=-1).mean()
    print(loss)
    print(loss2)
def dm02():
    y_true=torch.tensor([0,1,0],dtype=torch.float64)
    y_pred=torch.tensor([0.6901,0.5459,0.2469],dtype=torch.float64,requires_grad=True)
    criterion=nn.BCELoss()
    loss=criterion(y_pred,y_true).detach().numpy()
    loss2=-(torch.log(y_pred)*y_true).sum()-(torch.log(1-y_pred)*(1-y_true)).sum()
    print(loss2/3)
    print(loss)
if __name__=='__main__':
    dm02()
