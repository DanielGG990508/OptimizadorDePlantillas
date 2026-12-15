"""Genera la estructura base de un proyecto de AWS Lambda en Python (SAM)."""
from pathlib import Path

LAMBDA_FUNCTION = '''def lambda_handler(event, context):
    """Función principal para AWS Lambda."""
    return {
        "statusCode": 200,
        "body": "Hello from Lambda!",
    }
'''

TEST_LAMBDA = '''from src.lambda_function import lambda_handler


def test_lambda_handler():
    response = lambda_handler({}, None)
    assert response["statusCode"] == 200
'''

GITIGNORE = """# Python
__pycache__/
*.py[cod]

# Entornos virtuales
.venv/
venv/
.env

# AWS SAM
.aws-sam/
samconfig.toml

.DS_Store
"""

README = """# {nombre}

Proyecto de AWS Lambda en Python generado con OptimizadorDePlantillas.

```bash
pip install -r requirements.txt
python -m pytest
sam build && sam deploy --guided
```
"""

REQUIREMENTS = """boto3
pytest
"""

TEMPLATE_SAM = """AWSTemplateFormatVersion: "2010-09-09"
Transform: AWS::Serverless-2016-10-31
Description: {nombre}

Resources:
  MyLambdaFunction:
    Type: AWS::Serverless::Function
    Properties:
      Handler: src/lambda_function.lambda_handler
      Runtime: python3.12
      CodeUri: .
"""

ESTRUCTURA = {
    "src/__init__.py": "",
    "src/lambda_function.py": LAMBDA_FUNCTION,
    "src/utils.py": "",
    "tests/__init__.py": "",
    "tests/test_lambda_function.py": TEST_LAMBDA,
    ".gitignore": GITIGNORE,
    "README.md": README,
    "requirements.txt": REQUIREMENTS,
    "template.yaml": TEMPLATE_SAM,
}


def create_project(project_name, base_path="."):
    project_path = Path(base_path) / project_name
    for relativo, contenido in ESTRUCTURA.items():
        archivo = project_path / relativo
        archivo.parent.mkdir(parents=True, exist_ok=True)
        archivo.write_text(contenido.replace("{nombre}", project_name), encoding="utf-8")
    print(f"Proyecto '{project_name}' creado en {project_path.resolve()}")
    return project_path


if __name__ == "__main__":
    create_project(input("Ingresa el nombre del proyecto: ").strip())
