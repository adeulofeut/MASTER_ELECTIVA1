# Plantilla para una semana nueva

1. Copia `plantilla/semana_XX` a `ejercicios/semana_03` (usa **guion bajo**, no guion:
   el nombre de la carpeta tiene que ser un identificador válido de Python para que
   los tests puedan importarlo).
2. Escribe los enunciados en el `README.md` de esa carpeta.
3. Crea un `ejercicio_NN.py` por ejercicio, exponiendo una función por enunciado.
4. Copia `plantilla/test_semana_XX.py` a `tests/test_semana_03.py` y ajusta los imports.
5. Ejecuta `pytest` y commitea.

En PowerShell:

```powershell
Copy-Item -Recurse plantilla\semana_XX ejercicios\semana_03
Copy-Item plantilla\test_semana_XX.py tests\test_semana_03.py
```
