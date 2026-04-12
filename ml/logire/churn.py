from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler


def pre():
    df=pd.read_csv(filepath_or_buffer='C:\\Users\\HONOR\\Desktop\\churn.csv')
    df=pd.get_dummies(df)
    df.drop(columns=['Churn_No','gender_Male'],axis=1,inplace=True)
    df.rename(columns={'Churn_Yes':'flag'},inplace=True)
    df.info()
    v=df.flag.value_counts()
    print(v)
    sns.countplot(data=df,x='Contract_Month',hue='flag')
    plt.show()
    x=df[['Contract_Month','internet_other','PaymentElectronic']]
    y=df['flag']
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
    ft=StandardScaler()
    x_train=ft.fit_transform(x_train)
    x_test=ft.transform(x_test)
    estimator=LogisticRegression()
    estimator.fit(x_train,y_train)
    y_pred=estimator.predict(x_test)
    print(accuracy_score(y_test,y_pred))
    print(estimator.score(x_test,y_test))

if __name__=='__main__':
    pre()