import matplotlib.pyplot as plt
import numpy as np
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
def line():
    xpoints=np.array([-626,626])
    ypoints=np.array([-235,237])
    plt.plot(xpoints,ypoints)
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('线')
    plt.show()
if __name__ == '__main__':
    line()