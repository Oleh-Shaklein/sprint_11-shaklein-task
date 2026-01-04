import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib import pyplot as plt


def perform_eda(df):
    # описова статистика
    stats = pd.DataFrame(index=df.columns)
    stats['count'] = df.count()
    stats['mean'] = df.mean()
    stats['median'] = df.median()
    
    # беремо перше, якщо воно існує
    modes = df.mode()
    stats['mode'] = modes.iloc[0] if not modes.empty else np.nan
    stats['var'] = df.var()
    stats['std'] = df.std()
    stats['min'] = df.min()
    stats['max'] = df.max()
    stats['skew'] = df.skew()
    stats['kurtosis'] = df.kurtosis()

    # вox plot для візуального виявлення викидів
    fig_box, ax_box = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df, orient='v', ax=ax_box)
    ax_box.set_title('Діаграма розмаху для кожної змінної (пошук викидів)')
    plt.show()
    plt.close()

    # теплокарта кореляції
    corr = df.corr()
    fig_heat, ax_heat = plt.subplots(figsize=(6, 5))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap='coolwarm', ax=ax_heat)
    ax_heat.set_title('Теплокарта кореляційної матриці')
    plt.show()
    plt.close()

    # виявлення викидів за допомогою методу міжквартильного розмаху
    outliers = {}
    explanations = {}
    for col in df.columns:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        
        # значення що виходять за межі
        out_vals = df[(df[col] < lower) | (df[col] > upper)][col].tolist()
        outliers[col] = out_vals

        explanations[col] = (
            f"{col}: count={int(stats.loc[col,'count'])}, mean={stats.loc[col,'mean']:.3f}, "
            f"median={stats.loc[col,'median']:.3f}, detected_outliers={len(out_vals)}."
        )

    # виведення таблиці описової статистики для зручності
    print("Описова статистика:")
    print(stats.round(4))

    return stats, corr, outliers, explanations


if __name__ == "__main__":
    df = pd.DataFrame({
        'A': np.random.rand(50),
        'B': np.random.rand(50) * 10,
        'C': np.random.rand(50) * 100
    })
    
    stats, corr, outliers, explanations = perform_eda(df)
    
    print("\nПояснення:")
    for k, v in explanations.items():
        print(v)