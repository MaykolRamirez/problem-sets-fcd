#================================================================
#Convertir los .dta a Parquet (para que DuckDB los lea rápido)
#================================================================
# %%
import pandas as pd
import pyreadstat
import os

os.makedirs("data", exist_ok=True)

archivos = {
    "vivienda": "cpv2017_viv01.dta",
    "poblacion": "cpv2017_pob01.dta",
}

for nombre, ruta in archivos.items():
    df, meta = pyreadstat.read_dta(ruta, encoding="latin1")
    df.to_parquet(f"data/{nombre}.parquet", index=False, engine="fastparquet")

print("Listo, archivos parquet generados")


#================================================================
# Queries en DuckDB
#================================================================
# %%
import duckdb

con = duckdb.connect()

con.sql("""
CREATE VIEW vivienda AS SELECT * FROM read_parquet('data/vivienda.parquet');
CREATE VIEW poblacion AS SELECT * FROM read_parquet('data/poblacion.parquet');
""")

#================================================================
# % niños 0-5 en viviendas con baño no conectado a red pública
#================================================================

# %%
con.sql("""
SELECT
    COUNT(*)                                                    AS total_ninos,
    SUM(CASE WHEN v.c2_p10 NOT IN (1,2) THEN 1 ELSE 0 END)       AS ninos_sin_red_publica,
    ROUND(
        100.0 * SUM(CASE WHEN v.c2_p10 NOT IN (1,2) THEN 1 ELSE 0 END) / COUNT(*),
    2) AS pct_ninos_sin_red_publica
FROM poblacion p
JOIN vivienda v ON p.id_viv_imp_f = v.id_viv_imp_f
WHERE v.c2_p2 = 1                     -- sólo personas presentes
  AND p.c5_p4_1 BETWEEN 0 AND 5;      -- niños de 0 a 5 años
""").df()

#================================================================
# Grupos etarios + % afiliación a seguro de salud
#================================================================

# %%
con.sql("""
SELECT
    grupo_etario,
    COUNT(*)                     AS total_personas,
    SUM(afiliado)                AS total_afiliados,
    ROUND(100.0 * AVG(afiliado), 2) AS pct_afiliacion
FROM (
    SELECT
        p.*,
        CASE
            WHEN c5_p4_1 >= 0  AND c5_p4_1 < 5  THEN '0-5'
            WHEN c5_p4_1 >= 5  AND c5_p4_1 < 15 THEN '5-15'
            WHEN c5_p4_1 >= 15 AND c5_p4_1 < 35 THEN '15-35'
            WHEN c5_p4_1 >= 35 AND c5_p4_1 < 65 THEN '35-65'
            ELSE '65+'
        END AS grupo_etario,
        CASE
            WHEN c5_p4_1 >= 0  AND c5_p4_1 < 5  THEN 1
            WHEN c5_p4_1 >= 5  AND c5_p4_1 < 15 THEN 2
            WHEN c5_p4_1 >= 15 AND c5_p4_1 < 35 THEN 3
            WHEN c5_p4_1 >= 35 AND c5_p4_1 < 65 THEN 4
            ELSE 5
        END AS orden_grupo,
        CASE WHEN c5_p8_1 = 1 OR c5_p8_2 = 1 OR c5_p8_3 = 1
                  OR c5_p8_4 = 1 OR c5_p8_5 = 1 THEN 1 ELSE 0 END AS afiliado
    FROM poblacion p
    JOIN vivienda v ON p.id_viv_imp_f = v.id_viv_imp_f
    WHERE v.c2_p2 = 1
) sub
GROUP BY grupo_etario, orden_grupo
ORDER BY orden_grupo;
""").df()

#================================================================
# Tasa de empleo (15-64 años)
#================================================================

# %%
con.sql("""
WITH base AS (
    SELECT p.*
    FROM poblacion p
    JOIN vivienda v ON p.id_viv_imp_f = v.id_viv_imp_f
    WHERE v.c2_p2 = 1
      AND p.c5_p4_1 BETWEEN 15 AND 64
)
SELECT
    COUNT(*)                                                                          AS total_pet,        -- población en edad de trabajar (15-64)
    SUM(CASE WHEN c5_p16 = 1 OR c5_p17 IN (1,2,3,4,5) THEN 1 ELSE 0 END)               AS total_ocupados,
    ROUND(
        100.0 * SUM(CASE WHEN c5_p16 = 1 OR c5_p17 IN (1,2,3,4,5) THEN 1 ELSE 0 END) / COUNT(*),
    2) AS tasa_empleo
FROM base;
""").df()

