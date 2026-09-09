# Data Science & Software Engineering - Problem Sets

¡Bienvenido! Este repositorio recopila proyectos prácticos que van desde el **análisis metodológico y procesamiento masivo de datos** hasta la **arquitectura e implementación de sistemas**.

---

## ¿Qué vas a encontrar aquí?

### [Problem Set 1](./Problem%20Set%201) — Data Science & ETL
Análisis metodológico de Ciencia de Datos y pipeline de procesamiento con datos reales.
* **Metodología (P1):** Comparación entre **CRISP-DM** y **Data Science Trajectories (DST)**, tomando como caso de estudio a **Michelangelo de Uber**.
* **Procesamiento de datos (P2):** Pipeline en Python para limpiar, estandarizar y transformar microdatos de la **ENAHO (2019–2025)**, calculando tasas de no respuesta y agregaciones geográficas.
* **Tecnologías:** `Python`, `Pandas`, `CRISP-DM`.

---

### [Problem Set 3](./Problem%20Set%203) — Sistema de Gestión de Biblioteca
Aplicación interactiva construida bajo un diseño limpio por capas (**CLI + Lógica + SQLite**).
* **Base de datos autosuficiente:** Implementación con **SQLite** (vistas, triggers y transacciones ACID).
* **Funcionalidades:** Registro inteligente de libros (incremento de stock y deduplicación de autores sin distención de acentos o mayúsculas), búsqueda flexible en el catálogo y gestión de usuarios.
* **Diseño avanzado:** Propuesta para el control de transacciones en la gestión de préstamos concurrentes.
* **Tecnologías:** `Python`, `SQLite`, `SQL`.

---

## Estructura

¿Quieres probar el sistema de biblioteca interactivo inmediatamente? Solo clona el repo y corre:

```bash
cd "Problem Set 3"
python menu.py

.
├── Problem Set 1/
│   ├── p1/                 # Análisis metodológico (CRISP-DM vs DST)
│   └── p2/                 # Pipeline de procesamiento de datos ENAHO
│
└── Problem Set 3/
    ├── database.py         # Conexión, triggers, vistas y SQL
    ├── biblioteca.py       # Lógica del negocio
    └── menu.py             # Menú interactivo en terminal