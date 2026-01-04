import numpy as np
import pandas as pd
import plotly.express as px


def create_interactive_plotly(df):
    # Використовуєю hoverdata щоб показувати всі стовпці при наведенні курсору
    hover_cols = [c for c in df.columns if c not in ('x', 'y')]
    
    fig = px.scatter(
        df, x='x', y='y', 
        hover_data=hover_cols,
        title='Інтерактивний Scatter Plotly: x проти y',
        labels={'x': 'Вісь x', 'y': 'Вісь y'}
    )
    
    fig.update_layout(legend_title_text='Легенда')
    
    # у вебсередовищі або jupyter notebook цей графік буде інтерактивним
    fig.show()
    return fig

if __name__ == "__main__":
    df = pd.DataFrame({
        'x': np.random.rand(50), 
        'y': np.random.rand(50), 
        'id': np.arange(50)
    })
    
    create_interactive_plotly(df)