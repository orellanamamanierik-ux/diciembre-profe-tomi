import pandas as pd

def analizar_datos(df):
    if df is None or df.empty:
        print("No hay datos para analizar.")
        return None
    
    print("\n--- RESUMEN DE VENTAS (Fenix Grill) ---")
    print(df.head(10)) # Top 10 productos más vendidos
    
    # Producto estrella (el más vendido)
    producto_estrella = df.iloc[0]
    print(f"\n🏆 Producto más vendido: {producto_estrella['nombre']} con {producto_estrella['total_vendido']} unidades.")
    
    return df