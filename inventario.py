import json
from datetime import datetime
from pathlib import Path

class Producto:
    def __init__(self, codigo: str, nombre: str, stock: int, stock_minimo: int = 5):
        if stock < 0 or stock_minimo < 0:
            raise ValueError("El stock y el umbral minimo no pueden ser negativos.")
        self.codigo = codigo.strip().upper()
        self.nombre = nombre.strip()
        self.stock = int(stock)
        self.stock_minimo = int(stock_minimo)

    def to_dict(self) -> dict:
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "stock": self.stock,
            "stock_minimo": self.stock_minimo
        }

class GestorInventario:
    def __init__(self, archivo_db: str = "datos_inventario.json"):
        self.ruta_db = Path(archivo_db)
        self.productos: dict[str, Producto] = {}
        self.historial: list[dict] = []
        self._cargar()

    def _cargar(self) -> None:
        if self.ruta_db.exists():
            data = json.loads(self.ruta_db.read_text(encoding="utf-8"))
            self.productos = {p["codigo"]: Producto(**p) for p in data.get("productos", [])}
            self.historial = data.get("historial", [])

    def _guardar(self) -> None:
        payload = {
            "productos": [p.to_dict() for p in self.productos.values()],
            "historial": self.historial
        }
        self.ruta_db.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    def registrar_producto(self, codigo: str, nombre: str, stock: int, stock_minimo: int = 5) -> Producto:
        clave = codigo.strip().upper()
        if clave in self.productos:
            raise ValueError(f"El producto con codigo '{clave}' ya existe.")
        nuevo = Producto(clave, nombre, stock, stock_minimo)
        self.productos[clave] = nuevo
        self._registrar_evento("REGISTRO", clave, stock)
        self._guardar()
        return nuevo

    def consultar_productos(self, filtro: str = "") -> list[dict]:
        termino = filtro.strip().lower()
        return [
            p.to_dict() for p in self.productos.values()
            if not termino or termino in p.codigo.lower() or termino in p.nombre.lower()
        ]

    def actualizar_stock(self, codigo: str, delta: int) -> int:
        clave = codigo.strip().upper()
        if clave not in self.productos:
            raise KeyError(f"Producto '{clave}' no encontrado.")
        nuevo_stock = self.productos[clave].stock + int(delta)
        if nuevo_stock < 0:
            raise ValueError("Stock insuficiente para completar la salida.")
        self.productos[clave].stock = nuevo_stock
        tipo = "ENTRADA" if delta >= 0 else "SALIDA"
        self._registrar_evento(tipo, clave, delta)
        self._guardar()
        return nuevo_stock

    def alertas_stock_minimo(self) -> list[dict]:
        return [p.to_dict() for p in self.productos.values() if p.stock <= p.stock_minimo]

    def _registrar_evento(self, tipo: str, codigo: str, cantidad: int) -> None:
        self.historial.append({
            "fecha": datetime.now().isoformat(timespec="seconds"),
            "tipo": tipo,
            "codigo": codigo,
            "cantidad": cantidad
        })
