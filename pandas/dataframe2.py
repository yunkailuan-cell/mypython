import pandas as pd
data={
        'Site':['Google','Runoob','Wiki'],
        'Age':[10,12,13],
        'q':[1,7,4],
        'e':[1,78,None]
    }
df=pd.DataFrame(data,index=['a','b','c'],columns=['Site','Age','q','e'])
df.loc[df['Site']=='Google','Age']=15
df.loc[df['Site']=='Runoob','Age']=10
print(df)
df.drop(df.loc[df['Site']=='Google'].index,inplace=True)
print(df)