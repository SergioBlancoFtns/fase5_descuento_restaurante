# Curso: Fundamentos de Programacion (213022)
# Fase 5 - Evaluacion Final POA
# Problema 2: Promocion en el menu de un restaurante
"""
Problema 2: Un restaurante gestiona su menú mediante una matriz con
el siguiente formato:
[Nombre del producto, Categoría, Precio base]
Se requiere implementar una funcionalidad que aplique una promoción a
ciertos productos del menú.

Requisitos de desarrollo

• Matriz:
    Crear una matriz con al menos 6 productos, pertenecientes a
    diferentes categorías.

• Módulos:
    Implementar una función que calcule el precio final de un
    producto.

• Lógica de negocio:
    o Aplicar un 15% de descuento a los productos que:
        ▪ Pertenezcan a una categoría objetivo previamente
          definida, y
        ▪ Tengan un precio base mayor a un umbral
          establecido.
    o Mantener el precio base si no se cumplen las condiciones.

• Salida:
    Mostrar el nombre del producto, su precio base y el precio final
    luego de aplicar la promoción (si corresponde).
"""

# Constantes con la regla de negocio de la promocion
CATEGORIA_OBJETIVO = "Platos fuertes"   # categoria objetivo de la promocion
UMBRAL_PRECIO = 25000                   # precio base minimo para el descuento
DESCUENTO = 0.15                        # 15% de descuento


# Funcion que calcula el precio final de un producto.
# Recibe la categoria y el precio base y devuelve el precio final.
def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = round(precio_base - (precio_base * DESCUENTO))
    else:
        precio_final = precio_base
    return precio_final


# Matriz del menu: cada fila es [nombre, categoria, precio base]
menu = [
    ["Sopa de verduras", "Entradas", 9000],
    ["Pechuga a la plancha", "Platos fuertes", 28000],
    ["Bandeja paisa", "Platos fuertes", 35000],
    ["Ensalada cesar", "Ensaladas", 15000],
    ["Jugo natural", "Bebidas", 7000],
    ["Brownie con helado", "Postres", 12000],
    ["Sancocho de gallina", "Platos fuertes", 24000]
]

# Recorrido de la matriz para mostrar el resultado de cada producto
print("Promocion del menu -", "Categoria objetivo:", CATEGORIA_OBJETIVO,
      "- Umbral: $", UMBRAL_PRECIO)
print("Producto | Precio base | Precio final")
print("--------------------------------------")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(nombre, "| $", precio_base, "| $", precio_final)
