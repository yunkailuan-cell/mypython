import torch.nn as nn
def dm01():
    linear=nn.Linear(5,3)
    nn.init.uniform_(linear.weight,1,3)
    nn.init.uniform_(linear.bias)
    print(f'linear.weight: {linear.weight.data}')
    print(f'linear.bias: {linear.bias.data}')
def dm02():
    linear=nn.Linear(5,3)
    nn.init.constant_(linear.weight,3)
    nn.init.constant_(linear.bias,3)
    print(f'linear.weight: {linear.weight.data}')
    print(f'linear.bias: {linear.bias.data}')
def dm03():
    linear=nn.Linear(5,3)
    nn.init.zeros_(linear.weight)
    nn.init.zeros_(linear.bias)
    print(f'linear.weight: {linear.weight.data}')
    print(f'linear.bias: {linear.bias.data}')
def dm04():
    linear=nn.Linear(5,3)
    nn.init.ones_(linear.weight)
    nn.init.ones_(linear.bias)
    print(f'linear.weight: {linear.weight.data}')
    print(f'linear.bias: {linear.bias.data}')
def dm05():
    linear=nn.Linear(5,3)
    nn.init.normal_(linear.weight,4,1)
    nn.init.normal_(linear.bias,5,1)
    print(f'linear.weight: {linear.weight.data}')
    print(f'linear.bias: {linear.bias.data}')
def dm06():
    linear=nn.Linear(5,3)
    nn.init.kaiming_normal_(linear.weight,mode='fan_out',nonlinearity='relu')
    nn.init.constant_(linear.bias,0)
    print(f'linear.weight: {linear.weight.data}')
    print(f'linear.bias: {linear.bias.data}')
def dm07():
    linear=nn.Linear(5,3)
    nn.init.xavier_normal_(linear.weight)
    nn.init.constant_(linear.bias,0)
    print(f'linear.weight: {linear.weight.data}')
    print(f'linear.bias: {linear.bias.data}')
if __name__ == '__main__':
    dm06()