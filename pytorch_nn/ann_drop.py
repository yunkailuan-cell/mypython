import torch
import torch.nn as nn
def test():
    dropout=nn.Dropout(p=0.75)
    input=torch.randint(0,10,size=[1,4]).to(torch.float64)
    layer=nn.Linear(in_features=4,out_features=15,dtype=torch.float64)
    y=layer(input)
    y=torch.relu(y)
    print(y)
    y=dropout(y)
    print(y)
if __name__=='__main__':
    test()
