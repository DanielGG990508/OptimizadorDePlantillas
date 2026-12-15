# OptimizadorDePlantillas

Scripts para crear en segundos la estructura base de un proyecto nuevo, con buenas prácticas desde el inicio.

| Script | Genera |
|---|---|
| `plantilla_lambda.py` | Proyecto de AWS Lambda en Python con SAM (`template.yaml`), pruebas con pytest, `.gitignore` y README |
| `plantilla_rpa.py` | Proyecto Python con módulos de RPA, servicio de ML, configuración, pruebas y scripts |

## Uso

Solo necesita Python 3.

```bash
python plantilla_lambda.py   # pide el nombre del proyecto
python plantilla_rpa.py
```

## Pruebas

```bash
pip install -r requirements-dev.txt
ruff check .
python -m pytest
```

GitHub Actions corre las pruebas en cada push y pull request.

## Ideas para la fábrica

Esta herramienta puede crecer como el generador de proyectos de la fábrica: plantillas para back (Flask o FastAPI), front, IoT (ESP32 o Raspberry Pi), cada una con su CI ya configurado.
