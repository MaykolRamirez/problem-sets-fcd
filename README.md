# problem-sets-fcd

## Descripción

Este repositorio contiene el desarrollo del **Problem Set 1**, dividido en dos partes:

- **P1:** análisis metodológico de procesos de Ciencia de Datos.
- **P2:** procesamiento y transformación de datos de la ENAHO.

---

## P1 — Análisis metodológico

En esta sección se analiza el modelo **CRISP-DM** y se compara con el enfoque **Data Science Trajectories (DST)**.

Además, se utiliza **Michelangelo de Uber** como caso de estudio para identificar cómo las metodologías tradicionales de minería de datos se relacionan con plataformas modernas de Machine Learning y Ciencia de Datos.

El desarrollo se encuentra en:

`Problem Set 1/p1/CRISP-DM.md`

---

## P2 — Procesamiento de datos ENAHO

En esta sección se realiza el procesamiento del **Módulo 1 de la ENAHO**, utilizando información correspondiente al período **2019–2025**.

El procesamiento incluye:

- Lectura y preparación de archivos CSV.
- Limpieza y estandarización de variables.
- Selección de variables relevantes.
- Generación de porcentajes de la variable `result`.
- Transformación de datos para los años 2024 y 2025.
- Creación de una variable `target` para identificar la no respuesta.
- Generación de variables geográficas, urbano/rural y temporales.
- Cálculo de estadísticas agregadas de la tasa de no respuesta.

El desarrollo se encuentra en:

`Problem Set 1/p2/procesamiento.py`

---

## Tecnologías utilizadas

- **Python**
- **Pandas**
- Archivos **CSV**

---

## Estructura del repositorio

```text
problem-sets-fcd/
│
├── README.md
│
└── Problem Set 1/
    │
    ├── p1/
    │   └── CRISP-DM.md
    │
    └── p2/
        └── procesamiento.py