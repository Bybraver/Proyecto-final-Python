
# --------------------------------------------------
# MODULO: calcular_precio_final
# Descripcion: Aplica un 15% de descuento si el producto
# pertenece a la categoria objetivo Y su precio base
# es mayor al umbral definido. De lo contrario,
# mantiene el precio base.
# --------------------------------------------------
def calcular_precio_final(nombre, categoria, precio_base, categoria_objetivo, umbral):
    """
    Calcula el precio final de un producto aplicando descuento si corresponde.

    Parametros:
        nombre (str): Nombre del producto.
        categoria (str): Categoria del producto.
        precio_base (float): Precio base del producto.
        categoria_objetivo (str): Categoria a la que se aplica el descuento.
        umbral (float): Precio minimo para que aplique el descuento.

    Retorna:
        float: Precio final con o sin descuento.
        str: Indicador de si se aplico promocion o no.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - 0.15)
        estado = "DESCUENTO 15% APLICADO"
    else:
        precio_final = precio_base
        estado = "Sin promocion"
    return precio_final, estado


# --------------------------------------------------
# DATOS INICIALES - Matriz del menu del restaurante
# Formato: [Nombre del Producto, Categoria, Precio Base]
# --------------------------------------------------
menu = [
    ["Bandeja Paisa",        "Plato Principal", 32000],
    ["Sancocho de Gallina",  "Plato Principal", 28000],
    ["Ajiaco Bogotano",      "Plato Principal", 22000],
    ["Limonada de Coco",     "Bebida",          8000],
    ["Jugo Natural",         "Bebida",          6000],
    ["Tres Leches",          "Postre",          12000],
    ["Empanadas (3 und)",    "Entrada",         9000],
    ["Patacones con Hogao",  "Entrada",         11000],
    ["Churrasco Especial",   "Plato Principal", 45000],
]

# --------------------------------------------------
# CONFIGURACION DE LA PROMOCION
# --------------------------------------------------
CATEGORIA_OBJETIVO = "Plato Principal"
UMBRAL_PRECIO     = 25000   # Pesos colombianos
DESCUENTO         = 15      # Porcentaje

# --------------------------------------------------
# PROCESO PRINCIPAL - Recorrer la matriz y generar informe
# --------------------------------------------------
print("=" * 65)
print("       RESTAURANTE EL SABOR COLOMBIANO")
print("       Informe de Precios con Promocion Aplicada")
print("=" * 65)
print(f"  Promocion: {DESCUENTO}% de descuento en '{CATEGORIA_OBJETIVO}'")
print(f"  Aplica solo si Precio Base > ${UMBRAL_PRECIO:,.0f}")
print("=" * 65)
print(f"{'Producto':<25} {'Categoria':<18} {'Precio Base':>12} {'Precio Final':>13} {'Estado'}")
print("-" * 95)

for fila in menu:
    nombre       = fila[0]
    categoria    = fila[1]
    precio_base  = fila[2]

    precio_final, estado = calcular_precio_final(
        nombre, categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO
    )

    print(f"{nombre:<25} {categoria:<18} ${precio_base:>10,.0f} ${precio_final:>11,.0f}   {estado}")

print("-" * 95)
print("\n  Nota: El descuento aplica unicamente a productos de la")
print(f"  categoria '{CATEGORIA_OBJETIVO}' con precio base mayor a ${UMBRAL_PRECIO:,.0f}.")
print("=" * 65)