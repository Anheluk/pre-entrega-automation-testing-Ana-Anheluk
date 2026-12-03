# Proyecto final QA Automation

## Propósito del proyecto

Suite de pruebas automatizadas que cubre la interfaz web de [saucedemo.com](https://www.saucedemo.com) (login, inventario, carrito y checkout) y una API pública ([JSONPlaceholder](https://jsonplaceholder.typicode.com)). Incluye parametrización con datos externos, Page Object Model, logging y reportes HTML con capturas de pantalla en los fallos.

## Tecnologías utilizadas

- Python 3
- Selenium WebDriver (pruebas de UI)
- Requests (pruebas de API)
- pytest y pytest-html (ejecución y reportes)
- Page Object Model
- Git y GitHub

## Estructura del proyecto

```
Preentrega/
├── data/
│   ├── login_data.csv         # usuarios y resultado esperado
│   └── checkout_data.json     # datos del comprador
├── pages/                     # Page Object Model
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── conftest.py            # fixture del navegador y capturas en fallos
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   └── test_api.py
├── utils/
│   └── data_reader.py         # lectura de CSV y JSON
├── reports/                   # reporte HTML, log y capturas
├── pytest.ini
├── requirements.txt
└── README.md
```

## Casos de prueba

**Interfaz (Selenium)**
- `test_login.py`: login parametrizado desde CSV (usuario válido, usuario bloqueado y credenciales inválidas).
- `test_inventory.py`: valida título, productos, nombre y precio del primer producto, menú y filtro.
- `test_cart.py`: agrega un producto y verifica el contador y el contenido del carrito.
- `test_checkout.py`: checkout completo parametrizado desde JSON.

**API (Requests)**
- `test_api.py`: GET, GET con error 404, POST, DELETE y un flujo encadenado (se obtiene un usuario y se usa su id para crear un post).

## Manejo de datos de prueba

Los datos están en `data/` y se leen con `utils/data_reader.py`. Los tests usan `@pytest.mark.parametrize` para ejecutarse con cada conjunto de datos.

## Cómo instalar las dependencias

Requisitos: Python 3 y Google Chrome.

```bash
pip install -r requirements.txt
```

## Cómo ejecutar las pruebas

Todas las pruebas:

```bash
python -m pytest
```

Solo las de API o solo las de un archivo:

```bash
python -m pytest tests/test_api.py
python -m pytest tests/test_login.py
```

La configuración de pytest (reporte, log y formato) está en `pytest.ini`.

## Cómo interpretar los reportes

Al terminar la ejecución se generan tres cosas dentro de `reports/`:

- **`report.html`**: reporte con cada test, su estado (Passed / Failed), su duración y el detalle del error. Para los tests de interfaz que fallan, la captura de pantalla aparece dentro del reporte, a la derecha del detalle.
- **`execution.log`**: registro con fecha y hora, nivel, módulo y mensaje de cada paso clave (por ejemplo, "Login con usuario: standard_user"). Sirve para depurar.
- **`screenshots/`**: capturas de los tests que fallaron, con el nombre del test y la fecha y hora en el nombre del archivo.

## Notas

- Chrome se abre en modo incógnito y con perfil temporal para evitar avisos del gestor de contraseñas que interferían con el checkout.
- JSONPlaceholder simula las escrituras: el POST devuelve 201 pero no guarda datos reales.

## Autora

Anita Anheluk