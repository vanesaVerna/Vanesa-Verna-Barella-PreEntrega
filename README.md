# Proyecto de Automatización de SauceDemo
Automatización de pruebas funcionales sobre la web SauceDemo utilizando Selenium y Pytest.

## Objetivo del proyecto
Preentrega del curso de Automatización de Talento Tech utilizando buenas prácticas de Selenium y Pytest.

## Tecnologías utilizadas
- Python
- Selenium WebDriver
- Pytest
- WebDriver Manager

## Estructura del proyecto
```bash
PRELABAUTOMATIZACION/
│
├── tests/
│   └── test_saucedemo.py
│
├── utils/
│   └── helpers.py
│
├── conftest.py
├── requirements.txt
└── README.md
```

## Casos de prueba automatizados
- Login exitoso
- Validación del catálogo de productos
- Agregar productos al carrito
- Comprobar textos varios
- Validación de productos agregados

## Instalar las dependencias necesarias:
```bash
pip install selenium
```
```bash
pip install webdriver-manager
```
```bash
pip install pytest
```
```bash
pip install pytest-html
```
```bash
pip install -r requirements.txt
```

## Ejecutar todos los test:
```bash
pytest -v
```

## Ejecutar un test específico:
```bash
pytest tests/test_saucedemo.py::test_catalogo_productos -v
```
```bash
pytest tests/test_saucedemo.py::test_agregar_al_carrito -v
```

## Generar reporte HTML:
```bash
pytest -v --html=reporte.html
```

## Sitio probado
- https://www.saucedemo.com/
