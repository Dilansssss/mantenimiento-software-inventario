import os
import unittest
from inventario import GestorInventario

class TestReingenieriaInventario(unittest.TestCase):
    def setUp(self):
        self.db_test = "test_db.json"
        if os.path.exists(self.db_test):
            os.remove(self.db_test)
        self.gestor = GestorInventario(self.db_test)

    def tearDown(self):
        if os.path.exists(self.db_test):
            os.remove(self.db_test)

    def test_registro_y_unicidad_hu01(self):
        self.gestor.registrar_producto("P001", "Teclado Mecanico", 10, 4)
        with self.assertRaises(ValueError):
            self.gestor.registrar_producto("P001", "Duplicado", 5)

    def test_consulta_y_persistencia_hu02(self):
        self.gestor.registrar_producto("P002", "Mouse Optico", 8, 3)
        gestor_reiniciado = GestorInventario(self.db_test)
        self.assertEqual(len(gestor_reiniciado.consultar_productos("mouse")), 1)

    def test_movimientos_y_alertas_hu03_hu04_hu05(self):
        self.gestor.registrar_producto("P003", "Monitor 24", 6, 4)
        self.gestor.actualizar_stock("P003", -3)
        self.assertEqual(len(self.gestor.alertas_stock_minimo()), 1)
        self.assertEqual(len(self.gestor.historial), 2)
        with self.assertRaises(ValueError):
            self.gestor.actualizar_stock("P003", -10)

if __name__ == "__main__":
    unittest.main(verbosity=2)
