# Proyecto Final de Automatización QA - Fiorella Valente

## Descripción

Proyecto final desarrollado para el curso de **Automatización QA** de **Talento Tech**.

El objetivo del proyecto es automatizar pruebas funcionales sobre la aplicación web **SauceDemo** utilizando **Python, Selenium WebDriver y Pytest**, aplicando el patrón **Page Object Model (POM)** para mejorar la organización, reutilización y mantenimiento del código. Además, se implementan pruebas de API sobre **ReqRes** utilizando la librería **Requests**.

---

## Autora

**Fiorella Valente**

Proyecto Final del curso **Automatización QA** - **Talento Tech** (2026).

---

## Tecnologías utilizadas

- Python
- Selenium WebDriver
- Pytest
- Requests
- Pytest HTML
- Pytest Check
- Faker
- Git
- GitHub
- GitHub Actions

---

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/fiorellaValente/proyecto-final-automation-testing-fiorella-valente.git
```

Ingresar al proyecto:

```bash
cd proyecto-final-automation-testing-fiorella-valente
```

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activar el entorno virtual (Windows):

```bash
.venv\Scripts\activate
```

---

## Instalación de dependencias

```bash
pip install -r requirements.txt
```

---

## Estructura del proyecto

```text
config/
data/
pages/
reports/
tests/
tests_api/
utils/
```

---

## Funcionamiento de las pruebas

### Test Smoke

Verifica que la aplicación SauceDemo se encuentre disponible y accesible.

---

### Test Login

Realiza pruebas de inicio de sesión utilizando datos parametrizados desde un archivo CSV, contemplando:

- Usuario válido.
- Usuario bloqueado.
- Usuario con credenciales inválidas.

---

### Test Inventory

Verifica:

- Visualización correcta del inventario.
- Agregado de productos al carrito.
- Actualización del contador del carrito.

---

### Test Cart

Valida:

- Visualización del producto agregado.
- Cantidad de productos.
- Flujo correcto hacia el carrito.

---

### Test Checkout

Automatiza el proceso completo de compra:

- Ingreso de datos del cliente.
- Confirmación del pedido.
- Validación del mensaje final de compra.

---

### Test API

Se automatizan pruebas sobre la API pública de ReqRes:

- GET de usuario.
- POST para creación de usuario.
- DELETE de usuario.

Validando:

- Código de estado HTTP.
- Contenido de la respuesta JSON.
- Tiempo de respuesta.
- Campos esperados.

---

## Datos de prueba

El proyecto utiliza archivos externos para facilitar el mantenimiento de los casos de prueba.

### CSV

```
data/users.csv
```

Contiene los usuarios utilizados para las pruebas parametrizadas de Login.

### JSON

```
data/products.json
```

Contiene los productos utilizados en las pruebas del inventario.

---

## Ejecución de pruebas

Ejecutar toda la suite:

```bash
python -m pytest -v
```

Ejecutar únicamente las pruebas UI:

```bash
python -m pytest tests -v
```

Ejecutar únicamente las pruebas API:

```bash
python -m pytest tests_api -v
```

Ejecutar pruebas Smoke:

```bash
python -m pytest -m smoke -v
```

Ejecutar pruebas de Regresión:

```bash
python -m pytest -m regression -v
```

---

## Reportes

El proyecto genera automáticamente un reporte HTML en:

```
reports/report.html
```

Cuando una prueba de interfaz falla, se almacena automáticamente una captura de pantalla en:

```
reports/screens/
```

---

## Características implementadas

- Automatización de pruebas UI mediante Selenium WebDriver.
- Automatización de pruebas API mediante Requests.
- Implementación del patrón Page Object Model (POM).
- Uso de fixtures y parametrización con Pytest.
- Lectura de datos externos mediante archivos CSV y JSON.
- Generación automática de reportes HTML.
- Captura automática de evidencias en pruebas fallidas.
- Registro de ejecución mediante logging.
- Control de versiones utilizando Git y GitHub.
- Integración continua (CI) mediante GitHub Actions para ejecutar las pruebas automáticamente en cada push.

---

## Repositorio

GitHub:

https://github.com/fiorellaValente/proyecto-final-automation-testing-fiorella-valente