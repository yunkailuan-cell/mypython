import pandas as pd
def series():
    data=pd.Series([1,2,3,4,5,6,7,8,10],index=[1,2,3,4,5,6,7,8,10],name='value')
    print(data)
    data1={'a':1,'b':2,'c':3}
    data2=pd.Series(data1,index=['d','a','a','d'],name='value2')
    print(data2)
def dataframe():
    data=pd.DataFrame({'a':[1,2,3],'b':[4,5,6]},index=['a','b','c'])
    print(data)
    print(data['a']['a'])
    print(data['b']['c'])
    print(data.loc['a'])
    print(data['a'])
    print(data.loc['b']['a'])
if __name__ == '__main__':
 dataframe()