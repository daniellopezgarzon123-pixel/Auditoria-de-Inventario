#===============================================================
#   AUDITORIA DE INVENTARIOS
#   Matriz: [Código, Nombre, Stock Actual, Stock minimo]
#===============================================================

# --- MATRIZ DE INVENTARIO ---
inventario = [
    ["A01", "Mouse", 4, 10],
    ["A02", "Teclado", 15, 10],
    ["A03", "Diademas", 8, 15],
    ["A04", "HDMI", 10, 15],
    ["A05", "USB LAN", 32, 30],
]

# --- CALCULO DE STOCK ---

def calcular_pedido(stock_actual, stock_minimo):
    
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
    
# --- AUDITORIA ---
print("=" * 60)
print("======           AUDITORIA DE INVENTARIOS           ======\n")
print("="*60)
print(f"| {'Código': <8} | {'Nombre': <8} | {'Cantidad': >8} |{' Cand_minima': >6} | {' Pedido': >8}  |")
print("=" * 60)

lista_pedidos = []  

for articulo in inventario:
    codigo, nombre, stock_actual, stock_minimo = articulo
    cantidad_a_pedir = calcular_pedido(stock_actual, stock_minimo)
    
    print(f"| {codigo: <8} | {nombre: <8} | {stock_actual: >8} | {stock_minimo: >10} | {cantidad_a_pedir:>8}   | ")
    
  
    if cantidad_a_pedir > 0:
        lista_pedidos.append((codigo, nombre, cantidad_a_pedir))

# --- SALIDA ---

print("\n" + "=" * 60)
print("======         RESUMEN DE PEDIDOS A REALIZAR          ======\n")
print("="*60)
print(f"| {'Nombre': <12} | {'Realizar compra de':>30}            |")
print("="*60)

if lista_pedidos:
    for codigo, nombre, cantidad in lista_pedidos:
        print(f"| {nombre: <12} | {cantidad:>16} unidades                 |")
else:
    print("Todos los articulos tienen stock suficiente")

print("=" * 60)


print("======              AUDITORIA FINALIZADA              ======\n")
