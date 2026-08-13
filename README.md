# MASTER_ELECTIVA1 — Certificación Python

Repositorio de ejercicios de la certificación de Python. Los ejercicios se organizan
por semana/clase y cada uno tiene su test automático con `pytest`.

> Aún no hay ejercicios cargados: el repo tiene solo la estructura, a la espera del taller.

## Estructura

```
ejercicios/
  semana_01/
    README.md          <- enunciados de la semana
    ejercicio_01.py    <- una función por ejercicio
    ejercicio_02.py
  semana_02/
tests/
  test_semana_01.py    <- tests que verifican los ejercicios
plantilla/             <- plantillas para crear una semana nueva
```

Las carpetas usan **guion bajo** (`semana_01`) porque los tests las importan como
módulos de Python y un guion no es válido en un nombre de módulo.

Convención: cada ejercicio expone **funciones** (no código suelto), para que el test
pueda importarlas. Si quieres probar el ejercicio a mano, usa el bloque
`if __name__ == "__main__":` al final del archivo.

## Puesta en marcha

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows (PowerShell: .venv\Scripts\Activate.ps1)
pip install -r requirements.txt
```

## Ejecutar los tests

```bash
pytest                        # todos
pytest tests/test_semana_01.py    # una semana
pytest -k nombre_funcion      # un ejercicio concreto
pytest -v                     # detalle de cada caso
```

## Añadir una semana nueva

1. `Copy-Item -Recurse plantilla\semana_XX ejercicios\semana_01` (o copia la carpeta a mano).
2. Escribe los enunciados en `ejercicios/semana_01/README.md`.
3. Crea un `ejercicio_NN.py` por ejercicio.
4. Copia `plantilla/test_semana_XX.py` a `tests/test_semana_01.py` y ajusta los imports.
5. `pytest` y a commitear.

## Índice de semanas

| Semana | Tema | Ejercicios |
|--------|------|-----------|
| _(pendiente)_ | | |
