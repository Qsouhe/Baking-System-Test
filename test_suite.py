"""
Suite de pruebas unitarias - Actividad ACA
Sistema evaluado: Simple-Banking-System (version corregida y mejorada)
Base original: https://github.com/bizarrenebula/Simple-Banking-System
Tipo de prueba: Pruebas funcionales (unitarias)

Caso de prueba 1: CP-01 - Retiro (withdraw) con fondos suficientes
Caso de prueba 2: CP-02 - Retiro (withdraw) con fondos insuficientes
Caso de prueba 3: CP-03 - Aislamiento de datos entre instancias de Client
Caso de prueba 4: CP-04 - Deteccion de defecto: monto negativo en retiro
NOTA: CP-04 detecta un defecto en core/client.py SIN corregirlo.
      Si CP-04 falla, la prueba cumplio su objetivo: encontro el fallo.
"""

import sys
import unittest

from core.client import Client

GREEN = "\033[92m"
RED = "\033[91m"
WHITE = "\033[97m"
RESET = "\033[0m"


def c(text: str, color: str) -> str:
    return f"{color}{text}{RESET}"


class ColoredTestResult(unittest.TextTestResult):
    def startTest(self, test):
        super().startTest(test)
        name = test._testMethodDoc or test._testMethodName
        print(c(f"  >> Ejecutando: {name}", WHITE))

    def addSuccess(self, test):
        super().addSuccess(test)
        print(c(f"  [OK] {test._testMethodName}", GREEN))

    def addFailure(self, test, err):
        super().addFailure(test, err)
        print(c(f"  [FALLO] {test._testMethodName}", RED))
        if "CP04" in test._testMethodName or "CP-04" in (test._testMethodDoc or ""):
            print(c("         >>> DEFECTO DETECTADO EN EL SISTEMA (prueba cumplida) <<<", RED))
        print(c(f"         {self._exc_info_to_string(err, test).strip().splitlines()[-1]}", RED))

    def addError(self, test, err):
        super().addError(test, err)
        print(c(f"  [ERROR] {test._testMethodName}", RED))

    def printErrors(self):
        if self.wasSuccessful():
            print(c("\n  Todos los casos de prueba pasaron.", GREEN))
        else:
            print(c(f"\n  Casos fallidos: {len(self.failures)} | Errores: {len(self.errors)}", RED))
        super().printErrors()


class ColoredTestRunner(unittest.TextTestRunner):
    resultclass = ColoredTestResult


class TestClientWithdraw(unittest.TestCase):

    def setUp(self):
        self.cliente = Client("Ana Torres", 1000)
        self.saldo_inicial = self.cliente.get_balance()

    def test_CP01_withdraw_fondos_suficientes(self):
        """CP-01: Retiro con fondos suficientes"""
        ok, mensaje = self.cliente.withdraw(300)

        self.assertTrue(ok)
        self.assertEqual(self.cliente.get_balance(), 700)
        self.assertIn("700", mensaje)

    def test_CP02_withdraw_fondos_insuficientes(self):
        """CP-02: Retiro con fondos insuficientes"""
        ok, mensaje = self.cliente.withdraw(5000)

        self.assertFalse(ok)
        self.assertEqual(self.cliente.get_balance(), self.saldo_inicial)
        self.assertIn("Fondos insuficientes", mensaje)

    def test_CP04_detecta_defecto_monto_negativo(self):
        """CP-04: Deteccion de defecto - monto negativo en retiro"""
        # Comportamiento esperado (regla de negocio): rechazar montos <= 0
        # y NO modificar el saldo.
        monto_invalido = -100

        ok, mensaje = self.cliente.withdraw(monto_invalido)

        self.assertFalse(
            ok,
            "DEFECTO: withdraw(-100) retorna True; deberia rechazar montos negativos.",
        )
        self.assertEqual(
            self.cliente.get_balance(),
            self.saldo_inicial,
            f"DEFECTO: el saldo cambio de {self.saldo_inicial} a "
            f"{self.cliente.get_balance()}. Un monto negativo no debe alterar la cuenta.",
        )
        self.assertIn("positivo", mensaje.lower())


class TestClientAislamiento(unittest.TestCase):

    def test_CP03_aislamiento_entre_clientes(self):
        """CP-03: Aislamiento de datos entre instancias de Client"""
        cliente_1 = Client("Ana Torres", 1000)
        cliente_2 = Client("Luis Gomez", 500)

        self.assertIsNot(cliente_1.account, cliente_2.account)
        self.assertNotEqual(cliente_1.account["name"], cliente_2.account["name"])
        self.assertEqual(cliente_1.get_balance(), 1000)
        self.assertEqual(cliente_2.get_balance(), 500)

        cliente_1.withdraw(200)
        self.assertEqual(cliente_1.get_balance(), 800)
        self.assertEqual(cliente_2.get_balance(), 500)


def _print_banner():
    print()
    print(c("=" * 58, WHITE))
    print(c("  SIMPLE BANKING SYSTEM - SUITE DE PRUEBAS UNITARIAS", WHITE))
    print(c("  Actividad ACA | CP-01, CP-02, CP-03, CP-04", WHITE))
    print(c("=" * 58, WHITE))
    print(c("  CP-04 busca defectos SIN corregir el codigo fuente.", WHITE))
    print()


def _print_summary(result):
    total = result.testsRun
    fallos = len(result.failures) + len(result.errors)
    aprobados = total - fallos
    cp04_fallo = any("CP04" in test.id().split(".")[-1] for test, _ in result.failures)

    print()
    print(c("-" * 58, WHITE))
    print(c(f"  Resumen: {aprobados}/{total} aprobados", GREEN if fallos == 0 else RED))
    if cp04_fallo:
        print(c("  CP-04 FALLO -> Se detecto un defecto en el sistema.", RED))
        print(c("  (Esto es el resultado esperado de una prueba de deteccion.)", WHITE))
    elif fallos == 0:
        print(c("  Estado final: EXITOSO (no se detectaron defectos)", GREEN))
    else:
        print(c(f"  Estado final: FALLIDO ({fallos} caso(s))", RED))
    print(c("-" * 58, WHITE))
    print()


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.kernel32.SetConsoleMode(
                ctypes.windll.kernel32.GetStdHandle(-11), 7
            )
        except Exception:
            pass

    _print_banner()
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(sys.modules[__name__])
    runner = ColoredTestRunner(verbosity=0)
    result = runner.run(suite)
    _print_summary(result)
    sys.exit(0 if result.wasSuccessful() else 1)
