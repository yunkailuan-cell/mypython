import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score,confusion_matrix,precision_score,recall_score
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import joblib
def dm_LogisticRegression():
    df=pd.read_csv('C:\\Users\\HONOR\\Desktop\\breast-cancer-wisconsin.csv')
    # df.info()
    df.replace('?',np.nan,inplace=True)
    df=df.dropna()
    x=df.iloc[:,:-1]
    y=df.iloc[:,-1]
    print(type(x),type(y))
    x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=22)
    ft=StandardScaler()
    x_train=ft.fit_transform(x_train)
    x_test=ft.transform(x_test)
    estimator=LogisticRegression()
    estimator.fit(x_train,y_train)
    print(estimator.classes_)
    y_pred=estimator.predict(x_test)
    print(y_test)
    print(y_pred)
    accuracy=accuracy_score(y_test,y_pred)
    recall=recall_score(y_test,y_pred,pos_label=4)
    precision=precision_score(y_test,y_pred,pos_label=4)
    print(accuracy,recall,precision)
    print(confusion_matrix(y_test,y_pred,labels=[4,2]))
    print(estimator.score(x_test,y_test))
    joblib.dump(estimator,'./cancer')

if __name__=="__main__":
    dm_LogisticRegression()