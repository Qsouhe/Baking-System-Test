# Simple Banking System

Sistema bancario sencillo desarrollado en Python. Incluye una interfaz gráfica moderna (CustomTkinter) y una capa de lógica de negocio separada.

> Proyecto inspirado en el repositorio original [bizarrenebula/Simple-Banking-System](https://github.com/bizarrenebula/Simple-Banking-System). Esta versión amplía la idea base con GUI, refactorización por capas y suite de pruebas.

---

## Requisitos

- Python 3.10 o superior
- Dependencias listadas en `requirements.txt`:
  - `customtkinter` — interfaz gráfica
  - `PyMuPDF` — carga de iconos SVG

## Instalación

```bash
cd Simple-Banking-System
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt
```

---

## Ejecutar la aplicación

El punto de entrada es **`main.py`**. Desde la raíz del proyecto:

```bash
python main.py
```

Se abrirá la ventana gráfica del banco. Los datos se guardan **solo en memoria**; al cerrar la aplicación se pierden todas las cuentas creadas.

---

## Ejecutar las pruebas

Las pruebas unitarias funcionales se ejecutan con **`test_suite.py`**:

```bash
python test_suite.py
```

La suite incluye los casos **CP-01** a **CP-04** sobre la clase `Client`:

| Caso  | Descripción |
|-------|-------------|
| CP-01 | Retiro con fondos suficientes |
| CP-02 | Retiro con fondos insuficientes |
| CP-03 | Aislamiento de datos entre instancias de `Client` |
| CP-04 | Detección de defecto: monto negativo en retiro |

> **Nota sobre CP-04:** Esta prueba está diseñada para **detectar un defecto conocido** en `core/client.py` sin corregirlo. Si CP-04 falla, la prueba cumplió su objetivo: encontró el fallo en el sistema. El código de salida será `1` si algún caso falla.

---

## Estructura del proyecto

```
Simple-Banking-System/
├── main.py              # Punto de entrada de la aplicación
├── test_suite.py        # Suite de pruebas unitarias (CP-01 a CP-04)
├── requirements.txt
├── core/                # Lógica de negocio
│   ├── bank.py          # Banco: registro y autenticación de clientes
│   └── client.py        # Cliente: cuenta, retiros, depósitos y saldo
├── ui/                  # Interfaz gráfica
│   ├── app.py           # Ventana principal y navegación
│   ├── theme.py         # Colores, fuentes y estilos
│   ├── icon_loader.py   # Carga de iconos SVG
│   ├── components/      # Sidebar, modales, tarjeta virtual, etc.
│   └── views/           # Pantallas (inicio, login, operaciones, perfil…)
└── assets/icons/        # Iconos SVG (Lucide)
```

---

## Cómo funciona

### Capa core (`core/`)

El sistema se basa en dos clases principales:

**`Bank`** — Representa el banco. Mantiene una lista de clientes en memoria y ofrece:

- `update_db(client)` — Registra un nuevo cliente.
- `authentication(name, account_number)` — Busca un cliente por nombre y número de cuenta.

**`Client`** — Representa una cuenta bancaria. Al crearse, genera automáticamente un número de cuenta de 5 dígitos (entre 10000 y 99999) que actúa como credencial de acceso. Métodos:

- `withdraw(amount)` — Retira dinero si hay fondos suficientes. Devuelve `(éxito, mensaje)`.
- `deposit(amount)` — Deposita dinero en la cuenta.
- `get_balance()` — Devuelve el saldo actual.

### Interfaz gráfica (`ui/`)

La aplicación tiene **dos modos de navegación**:

**Modo invitado** (sin iniciar sesión):

- **Inicio** — Pantalla de bienvenida.
- **Crear cuenta** — Solicita nombre y depósito inicial; muestra el número de cuenta generado.
- **Iniciar sesión** — Autenticación con nombre y número de cuenta.

**Modo sesión** (tras el login, con barra lateral):

- **Resumen** — Vista general de la cuenta.
- **Operaciones** — Retiros y depósitos.
- **Mi cuenta** — Saldo y tarjeta virtual.
- **Perfil** — Datos del titular e historial de movimientos de la sesión.
- **Soporte** — Información de ayuda.
- **Cerrar sesión** — Vuelve al modo invitado.

Los movimientos realizados durante la sesión (retiros y depósitos) se registran en la vista de perfil. Las operaciones usan diálogos modales personalizados para confirmar montos y mostrar resultados.

### Flujo típico de uso

1. Ejecutar `python main.py`.
2. Crear una cuenta nueva (anotar el número de cuenta que se muestra).
3. Iniciar sesión con el nombre y el número de cuenta.
4. Realizar retiros o depósitos desde **Operaciones**.
5. Consultar saldo, tarjeta virtual y movimientos en las demás secciones.
6. Cerrar sesión cuando termine.

---

## Defecto conocido

En `core/client.py`, el método `withdraw()` **no valida montos negativos o cero**. Un retiro con valor negativo puede incrementar el saldo en lugar de rechazarse. Este comportamiento está documentado y cubierto por **CP-04** en `test_suite.py`.

---