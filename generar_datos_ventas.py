import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generar_datos_ventas_sinteticos(num_registros=1000):
    """
    Genera datos sintéticos de ventas con las siguientes columnas:
    - fecha: fecha de la venta
    - producto: nombre del producto
    - cantidad: cantidad vendida
    - precio: precio unitario
    """
    
    # Lista de productos de ejemplo
    productos = [
        "Laptop HP Pavilion", "iPhone 15", "Samsung Galaxy S24", "MacBook Air M2",
        "iPad Pro", "AirPods Pro", "Sony WH-1000XM5", "Nintendo Switch OLED",
        "PlayStation 5", "Xbox Series X", "Samsung QLED 4K TV", "Apple Watch Series 9",
        "Dell XPS 13", "Google Pixel 8", "OnePlus 11", "Asus ROG Strix",
        "Logitech MX Master 3S", "Corsair K100 RGB", "Razer DeathAdder V3",
        "SteelSeries Arctis Pro"
    ]
    
    # Generar fechas aleatorias en el último año
    fecha_inicio = datetime.now() - timedelta(days=365)
    fechas = [fecha_inicio + timedelta(days=random.randint(0, 365)) for _ in range(num_registros)]
    
    # Generar productos aleatorios
    productos_venta = [random.choice(productos) for _ in range(num_registros)]
    
    # Generar cantidades (1-10 unidades)
    cantidades = [random.randint(1, 10) for _ in range(num_registros)]
    
    # Generar precios realistas según el producto
    precios_base = {
        "Laptop HP Pavilion": (800, 1200),
        "iPhone 15": (900, 1100),
        "Samsung Galaxy S24": (800, 1000),
        "MacBook Air M2": (1200, 1600),
        "iPad Pro": (800, 1200),
        "AirPods Pro": (200, 300),
        "Sony WH-1000XM5": (300, 400),
        "Nintendo Switch OLED": (300, 350),
        "PlayStation 5": (400, 500),
        "Xbox Series X": (400, 500),
        "Samsung QLED 4K TV": (800, 1500),
        "Apple Watch Series 9": (400, 500),
        "Dell XPS 13": (1000, 1400),
        "Google Pixel 8": (600, 800),
        "OnePlus 11": (500, 700),
        "Asus ROG Strix": (1200, 2000),
        "Logitech MX Master 3S": (80, 120),
        "Corsair K100 RGB": (150, 200),
        "Razer DeathAdder V3": (60, 80),
        "SteelSeries Arctis Pro": (200, 300)
    }
    
    precios = []
    for producto in productos_venta:
        precio_min, precio_max = precios_base[producto]
        # Agregar variabilidad de ±10%
        variacion = random.uniform(0.9, 1.1)
        precio = random.uniform(precio_min, precio_max) * variacion
        precios.append(round(precio, 2))
    
    # Crear DataFrame
    datos_ventas = pd.DataFrame({
        'fecha': fechas,
        'producto': productos_venta,
        'cantidad': cantidades,
        'precio': precios
    })
    
    # Ordenar por fecha
    datos_ventas = datos_ventas.sort_values('fecha').reset_index(drop=True)
    
    return datos_ventas

def guardar_datos(datos, formato='csv'):
    """
    Guarda los datos en el formato especificado
    """
    if formato.lower() == 'csv':
        datos.to_csv('datos_ventas.csv', index=False, encoding='utf-8')
        print("Datos guardados en 'datos_ventas.csv'")
    elif formato.lower() == 'excel':
        datos.to_excel('datos_ventas.xlsx', index=False)
        print("Datos guardados en 'datos_ventas.xlsx'")
    else:
        print("Formato no soportado. Usando CSV por defecto.")
        datos.to_csv('datos_ventas.csv', index=False, encoding='utf-8')

if __name__ == "__main__":
    print("Generando datos sintéticos de ventas...")
    
    # Generar 1000 registros de ventas
    datos_ventas = generar_datos_ventas_sinteticos(1000)
    
    # Mostrar las primeras filas
    print("\nPrimeras 10 filas de datos generados:")
    print(datos_ventas.head(10))
    
    # Mostrar estadísticas básicas
    print("\nEstadísticas básicas:")
    print(f"Total de registros: {len(datos_ventas)}")
    print(f"Rango de fechas: {datos_ventas['fecha'].min().strftime('%Y-%m-%d')} a {datos_ventas['fecha'].max().strftime('%Y-%m-%d')}")
    print(f"Productos únicos: {datos_ventas['producto'].nunique()}")
    print(f"Total de ventas: {datos_ventas['cantidad'].sum()}")
    print(f"Valor total de ventas: ${datos_ventas['cantidad'].multiply(datos_ventas['precio']).sum():,.2f}")
    
    # Guardar en CSV
    guardar_datos(datos_ventas, 'csv')
    
    print("\n¡Datos sintéticos de ventas generados exitosamente!")
