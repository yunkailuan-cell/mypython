import torch
import torch.optim as optim
def dm01():
    w=torch.ones(3,requires_grad=True)
    loss=(w**2).sum()
    optimizer=optim.Adam([w],lr=0.01,betas=(0.9,0.99),eps=1e-8)
    for epoch in range(10000):
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        loss = (w ** 2).sum()
        print(f'{epoch} loss:{loss.item()}')
        print(f'{epoch}  w:{w.detach().numpy()}')
        print(f'{epoch}  grad:{w.grad.numpy()}')
if __name__=='__main__':
    dm01()