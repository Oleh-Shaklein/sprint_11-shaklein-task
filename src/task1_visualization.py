import matplotlib.pyplot as plt
import numpy as np
import collections


def plot_distribution(data):
    # будує гістограму розподілу категоріальних даних
    counts = collections.Counter(data)
    
    # сортує категорії у необхідному порядку
    categories = sorted(counts.keys())
    freqs = [counts[c] for c in categories]
    # призначає кольори для відомих категорій а для інших — стандартний цикл кольорів
    color_map = {'A': '#1f77b4', 'B': '#ff7f0e', 'C': '#2ca02c'}
    colors = [color_map.get(c, None) for c in categories]

    fig, ax = plt.subplots()
    bars = ax.bar(categories, freqs, color=colors)

    ax.set_xlabel('Категорія')
    ax.set_ylabel('Частота')
    ax.set_title('Частота категоріальних даних')
    ax.grid(axis='y', linestyle='--', alpha=0.6)

    # додає числові значення над стовпчиками
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height}', xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom')

    plt.show()
    # завершує роботу з фігурою
    plt.close()  
    return fig

if __name__ == "__main__":
    data = np.random.choice(['A', 'B', 'C'], size=100)
    plot_distribution(data)