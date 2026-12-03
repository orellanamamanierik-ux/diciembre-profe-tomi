import matplotlib.pyplot as plt
import seaborn as sns
import os

def generar_grafico(df):
    if df is None or df.empty:
        print("No hay datos para graficar.")
        return

    os.makedirs("resultados", exist_ok=True)
    
    plt.figure(figsize=(10, 6))
    sns.set_theme(style="whitegrid")
    
    # Tomamos el top 10 para que el gráfico sea legible
    top_df = df.head(10)
    
    ax = sns.barplot(
        x="total_vendido", 
        y="nombre", 
        data=top_df, 
        hue="nombre",
        palette="Blues_r",
        legend=False
    )
    
    plt.title("Top 10 Productos Más Vendidos - Fenix Grill", fontsize=14, fontweight='bold')
    plt.xlabel("Total Vendido (Unidades)", fontsize=12)
    plt.ylabel("Productos", fontsize=12)
    
    # Agregar los valores numéricos al lado de cada barra
    for p in ax.patches:
        width = p.get_width()
        ax.annotate(f'{int(width)}',
                    (width + 0.5, p.get_y() + p.get_height() / 2.),
                    ha='center', va='center',
                    fontsize=10, color='black',
                    xytext=(5, 0),
                    textcoords='offset points')

    plt.tight_layout()
    ruta_guardado = "resultados/productos_mas_vendidos.png"
    plt.savefig(ruta_guardado)
    plt.close()
    
    print(f"\n📊 Gráfico guardado exitosamente en la carpeta: {ruta_guardado}")