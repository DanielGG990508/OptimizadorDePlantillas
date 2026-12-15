import subprocess
import sys

import yaml

from plantilla_lambda import create_project
from plantilla_rpa import generar_proyecto


def test_plantilla_lambda_genera_proyecto_que_pasa_sus_pruebas(tmp_path):
    proyecto = create_project("mi-lambda", tmp_path)
    for archivo in ["src/lambda_function.py", "tests/test_lambda_function.py", "template.yaml", "README.md"]:
        assert (proyecto / archivo).exists()
    plantilla = yaml.load((proyecto / "template.yaml").read_text(), Loader=yaml.BaseLoader)
    funcion = plantilla["Resources"]["MyLambdaFunction"]
    assert funcion["Type"] == "AWS::Serverless::Function"
    assert funcion["Properties"]["Handler"] == "src/lambda_function.lambda_handler"
    comando = [sys.executable, "-m", "pytest", "-q"]
    resultado = subprocess.run(comando, check=False, cwd=proyecto, capture_output=True, text=True)
    assert resultado.returncode == 0, resultado.stdout


def test_plantilla_rpa_genera_estructura(tmp_path):
    base = generar_proyecto("mi-rpa", tmp_path)
    from pathlib import Path

    base = Path(base)
    for archivo in ["rpa/main_rpa.py", "ml_service/predict.py", "tests/test_rpa.py", ".gitignore"]:
        assert (base / archivo).exists()
