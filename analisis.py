# 1. Cargar datos del CSV
# 2. Calcular ventas totales por mes
# 3. Determinar producto más vendido y con mayor ingresos
# 4. Graficar ventas por mes
# 5. Graficar top 5 productos por ingresos

import pandas as pd
import matplotlib.pyplot as plt

# Cargar datos del CSV correcto
df = pd.read_csv('datos_ventas.csv')

# Convertir la columna fecha a datetime
df['fecha'] = pd.to_datetime(df['fecha'])

# Extraer el mes de la fecha
df['mes'] = df['fecha'].dt.to_period('M')

# Calcular ventas totales por mes (cantidad * precio)
ventas_por_mes = df.groupby('mes').agg({
    'cantidad': lambda x: (x * df.loc[x.index, 'precio']).sum()
}).rename(columns={'cantidad': 'ventas_totales'})

# Ordenar por mes
ventas_por_mes = ventas_por_mes.sort_index()

print("Ventas por mes:")
print(ventas_por_mes)

# Mostrar como DataFrame
print("\nVentas por mes (DataFrame):")
print(ventas_por_mes)

# Producto más vendido por cantidad
producto_mas_vendido = df.groupby('producto')['cantidad'].sum().sort_values(ascending=False)
print("\nTop 5 productos por cantidad vendida:")
print(producto_mas_vendido.head())

# Producto con mayor ingresos
producto_mayor_ingresos = df.groupby('producto', include_groups=False).apply(
    lambda x: (x['cantidad'] * x['precio']).sum()
).sort_values(ascending=False)
print("\nTop 5 productos por ingresos:")
print(producto_mayor_ingresos.head())

# Crear gráfico de ventas por mes
plt.figure(figsize=(12, 6))
ventas_por_mes.plot(kind='bar')
plt.title('Ventas Totales por Mes')
plt.xlabel('Mes')
plt.ylabel('Ventas Totales ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('ventas_por_mes.png')
plt.show()

# Crear gráfico de top 5 productos por ingresos
plt.figure(figsize=(10, 6))
producto_mayor_ingresos.head().plot(kind='bar')
plt.title('Top 5 Productos por Ingresos')
plt.xlabel('Producto')
plt.ylabel('Ingresos Totales ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('top_productos_ingresos.png')
plt.show()