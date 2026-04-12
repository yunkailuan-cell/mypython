import torch
def shape():
    t1=torch.tensor([[1,2,3],[4,5,6],[7,8,9]])
    t2=torch.reshape(t1,(1,9))
    print(t2)
    print(t2.squeeze(dim=0))
    t1=torch.tensor([1,2,3,4])
    t2=t1.unsqueeze(dim=0).unsqueeze(dim=0)
    print(t2)
    print(t2.squeeze(dim=0))
def trans():
    t1=torch.tensor([[1,2,3],[4,5,6],[7,8,9]])
    print(t1.transpose(0,1))
    t1=torch.tensor([[[1,2],[3,4]],[[5,6],[7,8]]])
    print(t1.permute(1,0,2))
def view():
    t1=torch.tensor([[1,2,3],[4,5,6]],dtype=torch.float64)
    print(t1.is_contiguous())
    print(t1.view(1, 6))
    t1=t1.transpose(0,1).contiguous()
    print(t1.is_contiguous())
def cat():
    t1=torch.tensor([1,2,3],dtype=torch.float64)
    t2=torch.tensor([4,5,6,7],dtype=torch.float64)
    print(torch.cat([t1,t2],dim=0))
    t3=torch.tensor([4,5,6],dtype=torch.float64)
    print(torch.stack([t1,t3]))
if __name__ == '__main__':
    view()
