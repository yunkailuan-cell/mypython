import torch
from torch.optim import lr_scheduler
import torch.optim as optim
import matplotlib.pyplot as plt

def dm01():
    LR,iteration,max_epoch=0.1,10,200
    y_true=torch.tensor([0])
    x=torch.tensor([1.0])
    w=torch.tensor([1.0],requires_grad=True)
    optimizer=optim.SGD([w],lr=LR,momentum=0.9)
    scheduler = lr_scheduler.StepLR(optimizer,step_size=50,gamma=0.9)
    lr_list,epoch_list=list(),list()
    for epoch in range(max_epoch):
        lr_list.append(scheduler.get_last_lr())
        epoch_list.append(epoch)
        for i in range(iteration):
            loss=((w*x-y_true)**2).sum()/2
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
        scheduler.step()
    plt.plot(epoch_list,lr_list,label="lr")
    plt.xlabel("epoch")
    plt.ylabel("lr")
    plt.legend()
    plt.show()
if __name__ == '__main__':
    dm01()
