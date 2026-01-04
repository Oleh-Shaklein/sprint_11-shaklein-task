import numpy as np
import seaborn as sns
import pandas as pd
from matplotlib import pyplot as plt


def create_scatter_plot(data):
    # створює діаграму розсіювання за допомогою seaborn та встановлення стилю сітки
    sns.set_style('whitegrid')
    fig, ax = plt.subplots(figsize=(7, 5))
    # створення діаграми розсіювання
    sns.scatterplot(
        x='x', y='y', data=data, ax=ax, 
        s=60, color='tab:blue', edgecolor='w', linewidth=0.5
    )

    ax.set_xlabel('Вісь x')
    ax.set_ylabel('Вісь y')
    ax.set_title('Діаграма розсіювання x проти y (Seaborn)')
    
    # налаштування сітки
    ax.grid(True, linestyle='--', alpha=0.6)
    plt.show()
    # закриваємо фігуру для звільнення памяті
    plt.close()
    return fig


if __name__ == "__main__":
    data = pd.DataFrame({
        'x': np.random.rand(50),
        'y': np.random.rand(50)
    })
    create_scatter_plot(data)