from sklearn.neighbors import KNeighborsClassifier
from sklearn.neighbors import KNeighborsRegressor
from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import StandardScaler
import numpy as np
def f1():
    x=[[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]]
    y=[1,1,1,1,1,2,2,3,3,3]
    ft=MinMaxScaler()
    x=ft.fit_transform(x)
    estimator=KNeighborsClassifier(n_neighbors=4)
    estimator.fit(x,y)
    y_pred=estimator.predict(ft.transform([[11]]))
    print(ft.data_max_)
    print(ft.data_min_)
    print(y_pred)
def f2():
    x_train=np.array([[0,0,1],[1,1,0],[3,10,10],[4,11,12]])
    y_train=np.array([0.1,0.2,0.3,0.4])
    estimator=KNeighborsRegressor(n_neighbors=2)
    ft=StandardScaler()
    x_train=ft.fit_transform(x_train)
    estimator.fit(x_train,y_train)
    y_pred=estimator.predict(ft.transform([[4,5,5]]))
    print(ft.var_)
    print(ft.mean_)
    print(ft.scale_)
    print(y_pred)
if __name__ == '__main__':
    f2()