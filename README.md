# Proyecto Final de Automatización QA - Fiorella Valente

## Descripción

Proyecto final desarrollado para el curso de **Automatización QA** de **Talento Tech**.

El objetivo del proyecto es automatizar pruebas funcionales sobre una aplicación web utilizando **Python, Selenium WebDriver y Pytest**, aplicando el patrón **Page Object Model (POM)**, parametrización de pruebas y datos externos (CSV y JSON). Además, se implementan pruebas de API utilizando la librería **Requests**.

---

## Autora

Fiorella Valente
Talento Tech - Automatización QA
2026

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

Crear entorno virtual:

```bash
python -m venv .venv
```

Activarlo:

Windows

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
- Flujo correcto hacia Checkout.

---

### Test Checkout

Automatiza el proceso completo de compra:

- Datos del cliente.
- Confirmación del pedido.
- Validación del mensaje final.

---

### Test API

Se automatizan pruebas sobre la API de ReqRes:

- GET Usuario.
- POST Crear Usuario.
- DELETE Usuario.

Validando:

- Código de estado.
- Respuesta JSON.
- Tiempo de respuesta.
- Campos esperados.

---

## Datos de prueba

El proyecto utiliza archivos externos para facilitar el mantenimiento de los casos de prueba.

### CSV

```
data/users.csv
```

Contiene usuarios para las pruebas de Login.

### JSON

```
data/products.json
```

Contiene productos utilizados en las pruebas del inventario.

---

## Ejecución de pruebas

Ejecutar todas las pruebas:

```bash
python -m pytest -v
```

Solo UI:

```bash
python -m pytest tests -v
```

Solo API:

```bash
python -m pytest tests_api -v
```

Solo Smoke:

```bash
python -m pytest -m smoke -v
```

---

## Reportes

El proyecto genera automáticamente un reporte HTML en:

```
reports/report.html
```

Además, cuando una prueba UI falla, se almacena automáticamente una captura de pantalla en:

```
reports/screens/
```

---

## Resultado del proyecto

El proyecto cuenta con:

- Automatización UI mediante Selenium.
- Automatización API mediante Requests.
- Implementación de Page Object Model.
- Datos externos CSV y JSON.
- Parametrización de pruebas.
- Reportes HTML.
- Capturas automáticas en fallos.
- Logging.
- Uso de Git para control de versiones.