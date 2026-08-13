# Fundamentos de Python 1 (PE1) — Laboratorios

Soluciones a los 30 laboratorios del curso **2026-2 Fundamentos de Python 1** de Cisco
Networking Academy (Python Essentials 1, ruta hacia la certificación **PCEP**).

Cada LAB es un archivo con el enunciado del curso en el docstring y la solución debajo.
Los datos de prueba oficiales de cada laboratorio están convertidos en tests de `pytest`.

## Estructura

```
ejercicios/
  modulo_02/   Tipos de datos, variables, E/S, operadores   (11 labs)
  modulo_03/   Booleanos, condicionales, bucles, listas     (14 labs)
  modulo_04/   Funciones, tuplas, diccionarios, excepciones ( 5 labs)
tests/
  test_modulo_02.py
  test_modulo_03.py
  test_modulo_04.py
```

El Módulo 1 es teoría e instalación de Python: no tiene laboratorios.

Cada archivo expone **funciones puras** (lo que los tests verifican) y un bloque
`if __name__ == "__main__":` con el programa tal como se entrega en NetAcad, con sus
`input()` y `print()`.

## Puesta en marcha

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Ejecutar

```powershell
pytest                                   # los 83 tests
pytest tests/test_modulo_03.py           # un módulo
pytest -k collatz                        # un laboratorio
python ejercicios\modulo_03\lab_3_2_15_collatz.py   # el programa interactivo
```

## Índice de laboratorios

### Módulo 2 — Tipos de datos, variables, operaciones básicas de E/S, operadores

| LAB | Tema | Archivo |
|-----|------|---------|
| 2.1.5 | Trabajando con la función print() | [lab_2_1_05_print_hola_mundo.py](ejercicios/modulo_02/lab_2_1_05_print_hola_mundo.py) |
| 2.1.12 | La función print() y sus argumentos | [lab_2_1_12_print_sep_end.py](ejercicios/modulo_02/lab_2_1_12_print_sep_end.py) |
| 2.1.13 | Dando formato a la salida | [lab_2_1_13_formato_salida.py](ejercicios/modulo_02/lab_2_1_13_formato_salida.py) |
| 2.2.6 | Literales de Python: cadenas | [lab_2_2_06_literales_cadenas.py](ejercicios/modulo_02/lab_2_2_06_literales_cadenas.py) |
| 2.4.7 | Variables | [lab_2_4_07_variables_manzanas.py](ejercicios/modulo_02/lab_2_4_07_variables_manzanas.py) |
| 2.4.9 | Variables: un convertidor simple | [lab_2_4_09_convertidor_millas_km.py](ejercicios/modulo_02/lab_2_4_09_convertidor_millas_km.py) |
| 2.4.10 | Operadores y expresiones | [lab_2_4_10_operadores_expresiones.py](ejercicios/modulo_02/lab_2_4_10_operadores_expresiones.py) |
| 2.5.3 | Comentarios | [lab_2_5_03_comentarios.py](ejercicios/modulo_02/lab_2_5_03_comentarios.py) |
| 2.6.9 | Entradas y salidas simples | [lab_2_6_09_entradas_salidas_simples.py](ejercicios/modulo_02/lab_2_6_09_entradas_salidas_simples.py) |
| 2.6.10 | Operadores y expresiones | [lab_2_6_10_operadores_expresiones.py](ejercicios/modulo_02/lab_2_6_10_operadores_expresiones.py) |
| 2.6.11 | Operadores y expresiones – 2 | [lab_2_6_11_hora_final.py](ejercicios/modulo_02/lab_2_6_11_hora_final.py) |

### Módulo 3 — Booleanos, ejecución condicional, bucles, listas

| LAB | Tema | Archivo |
|-----|------|---------|
| 3.1.6 | Variables: preguntas y respuestas | [lab_3_1_06_comparacion_n_100.py](ejercicios/modulo_03/lab_3_1_06_comparacion_n_100.py) |
| 3.1.10 | Operadores de comparación y ejecución condicional | [lab_3_1_10_espatifilo.py](ejercicios/modulo_03/lab_3_1_10_espatifilo.py) |
| 3.1.11 | Fundamentos de if-else | [lab_3_1_11_calculadora_impuestos.py](ejercicios/modulo_03/lab_3_1_11_calculadora_impuestos.py) |
| 3.1.12 | Fundamentos de if-elif-else | [lab_3_1_12_anio_bisiesto.py](ejercicios/modulo_03/lab_3_1_12_anio_bisiesto.py) |
| 3.2.4 | Adivina el número secreto | [lab_3_2_04_adivina_numero_secreto.py](ejercicios/modulo_03/lab_3_2_04_adivina_numero_secreto.py) |
| 3.2.7 | Bucle for: contando mississippily | [lab_3_2_07_mississippi.py](ejercicios/modulo_03/lab_3_2_07_mississippi.py) |
| 3.2.9 | La sentencia break | [lab_3_2_09_chupacabra.py](ejercicios/modulo_03/lab_3_2_09_chupacabra.py) |
| 3.2.10 | continue: el Feo Devorador de Vocales | [lab_3_2_10_devorador_vocales_feo.py](ejercicios/modulo_03/lab_3_2_10_devorador_vocales_feo.py) |
| 3.2.11 | continue: el Lindo Devorador de Vocales | [lab_3_2_11_devorador_vocales_lindo.py](ejercicios/modulo_03/lab_3_2_11_devorador_vocales_lindo.py) |
| 3.2.14 | Fundamentos del bucle while | [lab_3_2_14_piramide.py](ejercicios/modulo_03/lab_3_2_14_piramide.py) |
| 3.2.15 | La hipótesis de Collatz | [lab_3_2_15_collatz.py](ejercicios/modulo_03/lab_3_2_15_collatz.py) |
| 3.4.6 | Los fundamentos de las listas | [lab_3_4_06_lista_sombrero.py](ejercicios/modulo_03/lab_3_4_06_lista_sombrero.py) |
| 3.4.11 | Los fundamentos de las listas: los Beatles | [lab_3_4_11_beatles.py](ejercicios/modulo_03/lab_3_4_11_beatles.py) |
| 3.6.6 | Operaciones con listas | [lab_3_6_06_eliminar_repeticiones.py](ejercicios/modulo_03/lab_3_6_06_eliminar_repeticiones.py) |

### Módulo 4 — Funciones, tuplas, diccionarios, excepciones

| LAB | Tema | Archivo |
|-----|------|---------|
| 4.3.4 | Un año bisiesto | [lab_4_3_04_anio_bisiesto.py](ejercicios/modulo_04/lab_4_3_04_anio_bisiesto.py) |
| 4.3.5 | Cuántos días tiene un mes | [lab_4_3_05_dias_del_mes.py](ejercicios/modulo_04/lab_4_3_05_dias_del_mes.py) |
| 4.3.6 | Día del año | [lab_4_3_06_dia_del_anio.py](ejercicios/modulo_04/lab_4_3_06_dia_del_anio.py) |
| 4.3.7 | Números primos | [lab_4_3_07_numeros_primos.py](ejercicios/modulo_04/lab_4_3_07_numeros_primos.py) |
| 4.3.8 | Conversión del consumo de combustible | [lab_4_3_08_consumo_combustible.py](ejercicios/modulo_04/lab_4_3_08_consumo_combustible.py) |

## Notas sobre el material del curso

La traducción al español del curso tiene algunas inconsistencias entre el enunciado y la
salida esperada. En esos casos manda la **salida esperada**, que es la que evalúa el
laboratorio, y la discrepancia queda anotada en el docstring del archivo:

- **3.1.10** — el enunciado dice `ESPATIFILIO` en mayúsculas; los datos de prueba usan
  `Espatifilo`.
- **3.1.12** — el enunciado dice "Año Común"; la salida esperada dice `Año comun`.
- **3.2.7** — el enunciado cierra con "¡Listos o no, ahí voy!"; la salida esperada dice
  `Lista o no, aquí vengo!`.
- **2.6.10** — la expresión a evaluar aparece solo como imagen. La fórmula
  `1/(x + 1/(x + 1/(x + 1/x)))` se dedujo y se verificó contra los cuatro datos de prueba.
- **4.3.8** — el orden de las operaciones cambia el último bit del resultado. La
  implementación usa el agrupamiento que reproduce exactamente los seis valores esperados.
