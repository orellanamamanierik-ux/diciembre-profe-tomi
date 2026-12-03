from consultas import obtener_productos_mas_vendidos
from analisis import analizar_datos
from graficos import generar_grafico

def main():
    print("Iniciando análisis de Fenix Grill...")
    
    # 1. Obtener datos de la base de datos usando SQL y Pandas
    df_ventas = obtener_productos_mas_vendidos()
    
    # 2. Analizar datos con Pandas
    df_analizado = analizar_datos(df_ventas)
    
    # 3. Generar gráficos con Matplotlib y Seaborn
    generar_grafico(df_analizado)
    
    print("\n¡Proceso finalizado con éxito!")

if __name__ == "__main__":
    main()