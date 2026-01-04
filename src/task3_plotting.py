import numpy as np
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  

def plot_1d(data):
    # 1D лінійний графік для послідовності значень
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(data, marker='o', linestyle='-', color='tab:green')
    ax.set_xlabel('Індекс')
    ax.set_ylabel('Значення')
    ax.set_title('1D лінійний графік')
    ax.grid(True, linestyle='--', alpha=0.6)

    plt.show()
    plt.close()
    return fig


def plot_2d(x, y):
    # 2D діаграма розсіювання
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.scatter(x, y, c='tab:purple', alpha=0.75)
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_title('2D діаграма розсіювання')
    ax.grid(True, linestyle='--', alpha=0.6)

    plt.show()
    plt.close()
    return fig


def plot_3d(x, y, z):
    # 3D діаграма розсіювання з використанням Axes3D у Matplotlib.
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(111, projection='3d')
    # встановлює колір залежно від висоти
    sc = ax.scatter(x, y, z, c=z, cmap='viridis', depthshade=True)
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title('3D діаграма розсіювання')
    fig.colorbar(sc, ax=ax, shrink=0.6, label='Значення Z')

    plt.show()
    plt.close()
    return fig


if __name__ == "__main__":
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    z = np.cos(x)

    plot_1d(x)
    plot_2d(x, y)
    plot_3d(x, y, z)