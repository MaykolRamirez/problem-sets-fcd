# Problem Set 4 — SQL Analítico e Indicadores (Censo 2017)

Cálculo de 3 indicadores sociodemográficos para la región Amazonas usando **DuckDB** sobre los microdatos del Censo 2017 (INEI): vivienda y población.

## Indicadores calculados

1. % de niños de 0 a 5 años en hogares sin baño conectado a la red pública de desagüe.
2. % de afiliación a seguro de salud por grupo etario (`0-5`, `5-15`, `15-35`, `35-65`, `65+`).
3. Tasa de empleo de la población en edad de trabajar (15-64 años).

Todas las consultas se restringen a viviendas ocupadas con personas presentes (`c2_p2 = 1`).

## Requisitos

```bash
pip install pandas pyreadstat fastparquet duckdb
```

## Estructura

```
Problem Set 4/
├── cpv2017_viv01.dta    # Microdato de vivienda 
├── cpv2017_pob01.dta    # Microdato de población 
├── data/                # carpeta generada automáticamente
└── cpv.py               # Script con todo el pipeline (celdas # %%)
```

## Cómo usarlo

1. Coloca `cpv2017_viv01.dta` y `cpv2017_pob01.dta` en la raíz del proyecto, junto a `cpv.py`.
2. Corre el script celda por celda (VS Code / Jupyter, marcadas con `# %%`) o de corrido:
   ```bash
   python cpv.py
   ```

La carpeta `data/` no necesita existir de antemano: el script la crea automáticamente (`os.makedirs("data", exist_ok=True)`) antes de generar los Parquet.

El script hace lo siguiente, en orden:

1. **Conversión a Parquet**: lee ambos `.dta` con `pyreadstat` (encoding `latin1`) y los guarda en `data/` como Parquet, para que DuckDB los consulte rápido.
2. **Vistas en DuckDB**: crea las vistas `vivienda` y `poblacion` apuntando a esos Parquet.
3. **3 queries independientes**, cada una en su propia celda, que devuelven un `DataFrame` con el detalle (totales y conteos).

## Tecnologías

`Python`, `pandas`, `pyreadstat`, `fastparquet`, `DuckDB`.