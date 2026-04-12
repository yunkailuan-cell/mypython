import torch
from torch import nn


def bn():
    torch.manual_seed(12)
    eps = 1e-5
    m=nn.BatchNorm3d(7,eps=eps,momentum=0.1,affine=True,dtype=torch.float64)
    input=torch.randn(7,7,100,100,100,dtype=torch.float64)
    print("input->",input)
    output1=m(input)
    print("output1->",output1)
    mean=torch.mean(input,dim=[0,2,3,4],keepdim=True)
    var=torch.var(input,dim=[0,2,3,4],keepdim=True,unbiased=False)
    output2=(input-mean)*torch.rsqrt(var+eps)

    print("output2-output->",output2-output1)
    print(((output1-output2).abs()).sum())
    print(mean.shape, var.shape)
if __name__=="__main__":
    bn()
