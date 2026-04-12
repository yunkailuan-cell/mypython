import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression,SGDRegressor,Lasso,Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error



def boston1():
    data_url = "http://lib.stat.cmu.edu/datasets/boston"
    raw_df = pd.read_csv(data_url, sep=r"\s+", skiprows=22, header=None)
    data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
    target = raw_df.values[1::2, 2]
    x_train,x_test,y_train,y_test=train_test_split(data,target,test_size=0.2,random_state=22)
    ft=StandardScaler()
    x_train=ft.fit_transform(x_train)
    x_test=ft.transform(x_test)
#    estimator=LinearRegression()
    estimator=SGDRegressor(max_iter=500,random_state=22,fit_intercept=True)
    estimator.fit(x_train,y_train)
    print(f"estimator.coef_={estimator.coef_}")
    print(f"estimator.intercept_={estimator.intercept_}")
    y_pred=estimator.predict(x_test)
    print(f"y_pred={y_pred}")
    error=mean_squared_error(y_test,y_pred)
    print(f"error={error}")
if __name__=="__main__":
    boston1()