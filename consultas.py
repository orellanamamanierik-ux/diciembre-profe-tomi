from conexion import conectar_db
import pandas as pd

def obtener_productos_mas_vendidos():
    conexion = conectar_db()
    if not conexion:
        return None
    
    # Consulta SQL para calcular el total vendido por producto
    query = """
        SELECT p.nombre, SUM(dp.cantidad) AS total_vendido
        FROM detalle_pedidos dp
        INNER JOIN productos p ON dp.producto_id = p.id
        GROUP BY p.id, p.nombre
        ORDER BY total_vendido DESC;
    """
    
    try:
        df = pd.read_sql(query, conexion)
        conexion.close()
        return df
    except Exception as e:
        print(f"Error al ejecutar la consulta: {e}")
        conexion.close()
        return None