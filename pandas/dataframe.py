
import numpy as np
import pandas as pd

def c1():
    data=[['Google',10],['Runoob',12],['Wiki',13]]
    df=pd.DataFrame(data,columns=['Site','Age'])
    df['Age']=df['Age'].astype(int)
    df['Site']=df['Site'].astype(str)
    df['2*Age']=df['Age']*2
    print(df)
def c2():
    data={
        'Site':['Google','Runoob','Wiki'],
        'Age':[10,12,13]
    }
    df=pd.DataFrame(data,index=['a','b','c'],columns=['Site','Age'])
    df['Age']=df['Age'].astype(int)
    print(df)
def c3():
    data=[{'Site':'Google','Age':10},{'Site':'Runoob','Age':12},{'Site':'Wiki','Age':13}]
    df=pd.DataFrame(data,index=['a','b','c'],columns=['Site','Age'])
    df['Age']=df['Age'].astype(int)
    print(df)
def c4():
    data = [['Google', 10], ['Runoob', 12], ['Wiki', 13]]
    df=pd.DataFrame(np.array(data),index=['a','b','c'],columns=['Site','Age'])
    print(df)
if __name__ == '__main__':
    c4()
