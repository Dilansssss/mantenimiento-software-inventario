inventario = []
def registrar_producto(c, n, s): inventario.append({'codigo': c, 'nombre': n, 'stock': s})
def consultar_productos(): return inventario
