import numpy as np
import Flask
def Save1():
    a=np.arange(0,10,1)
    b=np.arange(0,10,1)
    np.save('as',a)
    np.save('b',b)
def load1():
    a=np.load('as.npy')
    b=np.load('b.npy')
    print(a)
    print(b)
def Save2():
    a=np.arange(0,10,1)
    b=np.arange(0,8,1)
    c=np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
    np.savez('z.npz', a, b, save=c)
    r=np.load('z.npz')
    print(r['save'])
def Save3():
    a=np.arange(0,10,1)
    np.savetxt('asd.txt', a, fmt='%d')
    print(np.loadtxt('asd.txt'))
if __name__=='__main__':
    load1()