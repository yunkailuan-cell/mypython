
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split,GridSearchCV
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler


def f1():
    my_dataset = load_iris()
    iris_d= pd.DataFrame(my_dataset['data'], columns=my_dataset['feature_names'])
    print(iris_d.head())
    col1=iris_d.columns[1]
    col2=iris_d.columns[3]
    iris_d['Species']=my_dataset.target
    sns.lmplot(x=col1,y=col2,data=iris_d,hue='Species')
    plt.xlabel(col1)
    plt.ylabel(col2)
    plt.title('iris')
    plt.show()
def f2():
    my_dataset = load_iris()
    x_train, x_test, y_train, y_test = train_test_split(my_dataset['data'], my_dataset['target'], test_size=0.2, random_state=42)
    print(len(x_train))
    print(len(y_train))
    print(len(x_test))
    print(len(y_test))
    print(len(my_dataset.data))
    print(len(my_dataset.target))
def f3():
    my_dataset = load_iris()
    x_train,x_test,y_train,y_test=train_test_split(my_dataset['data'],
                                                   my_dataset['target'], test_size=0.2, random_state=42)
    ft=StandardScaler()
    x_train=ft.fit_transform(x_train)
    x_test=ft.transform(x_test)
    estimator = KNeighborsClassifier(n_neighbors=10)
    estimator.fit(x_train,y_train)
    y_pred=estimator.predict(x_test)
    print(y_pred)
    print(y_test)
    my_score = estimator.score(x_train,y_train)
    print(my_score)
    my_score =accuracy_score(y_test,y_pred)
    print(my_score)
    my_score = accuracy_score(estimator.predict(x_train),y_train)
    print(my_score)
def f4():
    my_dataset = load_iris()
    x_train,x_test,y_train,y_test=train_test_split(my_dataset['data'],my_dataset['target'],test_size=0.2, random_state=42)
    ft=StandardScaler()
    x_train=ft.fit_transform(x_train)
    x_test=ft.transform(x_test)
    estimator = KNeighborsClassifier()
    param_grid = {'n_neighbors':[3,5,7,10]}
    estimator=GridSearchCV(estimator,param_grid=param_grid,cv=9)
    estimator.fit(x_train,y_train)
    print(estimator.best_params_)
    print(estimator.best_estimator_)
    print(estimator.best_score_)
    print(estimator.cv_results_)
    my_score = estimator.score(x_test,y_test)
    print(my_score)
if __name__ == '__main__':
    f4()

