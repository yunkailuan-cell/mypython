from sklearn.linear_model import LinearRegression
def dm01():
    x=[[160],[164],[172],[174],[180]]
    y=[56.3,60.6,65.1,68.5,75]
    estimator = LinearRegression()
    estimator.fit(x,y)
    print(estimator.coef_)
    print(estimator.intercept_)
    y_pred=estimator.predict([[176]])
    print(y_pred)
if __name__ == '__main__':
    dm01()