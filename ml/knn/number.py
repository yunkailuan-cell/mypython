import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from collections import Counter
from sklearn.model_selection import train_test_split,GridSearchCV
from sklearn.metrics import accuracy_score
def show_digits(idx:int):
    df=pd.read_csv('./手写数字识别.csv')
    if idx<0 or idx>len(df)-1:
        return
    x=df.iloc[:,1:]
    y=df.iloc[:,0]
    print(f"数据基本信息：{x.shape}" )
    print(f"数据比例{Counter(y)}")
    print(f"当前数字标签{y[idx]}")
    data_=x.iloc[idx].values
    data_=data_.reshape(28,28)
    plt.axis('off')
    plt.imshow(data_,cmap="grey")
    plt.show()
def train_model():
    df=pd.read_csv('C:\\Users\\HONOR\\Desktop\\手写数字识别.csv')
    x=df.iloc[:,1:]/255
    y=df.iloc[:,0]
    x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=0,stratify=y)
    knn=KNeighborsClassifier(n_neighbors=3)
    knn.fit(x_train,y_train)
    accuracy=knn.score(x_test,y_test)
    print(accuracy)
    joblib.dump(knn,'./knn.joblib')
def te_model():
    img=plt.imread('./demo.png')
    plt.imshow(img,cmap="gray")
    plt.show()
    knn=joblib.load('./knn.joblib')
    y_pred=knn.predict(img.reshape(1,-1))
    print(type(img))
    print(np.max(img))
    print(f"你绘制的图像是{y_pred}")
if __name__=="__main__":
    show_digits(13344)