# Maria Fernanda Diaz Moreno
# Grupo: 213022_904
# PROBLEMA 2 - Sistema de promociones de un restaurante

menu = [
    ["Nachos con queso", "Entrada",12000],
    ["Aros de cebolla", "Entrada", 10000],
    ["Sopa de tortilla", "Entrada", 15000],
    ["Burrito de pollo", "Plato fuerte", 27000],
    ["Burrito de carne", "Plato fuerte", 30000],
    ["Burrito vegetariano", "Plato fuerte", 25000],
    ["Enchiladas de mariscos", "Plato fuerte", 35000],
    ["Enchiladas al pastor", "Plato fuerte", 32000],
    ["Guacamole", "Acompañamiento", 6500],
    ["Jalapeños", "Acompañamiento", 9000],
    ["Arroz con frijoles", "Acompañamiento", 7500],
]
def calcular_precio_final(precio,categoria):
    if categoria == "Plato fuerte" and precio > 20000:
        descuento = precio * 0.15
        precio_final = precio - descuento
        mensaje_descuento = "SI APLICA PARA DESCUENTO DEL 15%"
    else: 
        precio_final = precio
        mensaje_descuento = "NO APLICA PARA DESCUENTO DEL 15%"
    return precio_final, mensaje_descuento

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]
    precio_final, mensaje_descuento = calcular_precio_final(precio, categoria)

    print("Producto:", nombre, "-", "Categoria:", categoria)
    print("Precio base: $", precio)
    print("Descuento:", mensaje_descuento)
    print("Precio final: $", precio_final)
    print("------------------------------------------------")
    