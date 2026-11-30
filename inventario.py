inventario = []
def registrar_producto(c, n, s): inventario.append({'codigo': c, 'nombre': n, 'stock': s})
def consultar_productos(): return inventario

historial = []
def actualizar_stock(c, cant): historial.append((c, cant))
def alertas_stock_minimo(): return [p for p in inventario if p['stock'] <= 5]
