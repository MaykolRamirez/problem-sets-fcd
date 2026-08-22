# ============================================================
# ENTENDIENDO LOS DATOS
# ============================================================

# ============================================================
# LIMPIEZA, SELECCIÓN Y GENERACIÓN DE INDICADORES
# DE LA ENAHO – MÓDULO 1 (2019–2025)
# ============================================================

# %%
# ============================================================
# 1. IMPORTAR LIBRERÍAS
# ============================================================

import os
import pandas as pd

print("Librerías cargadas correctamente.")

# %%
# ============================================================
# 2. CONFIGURACIÓN DE RUTAS Y VARIABLES
# ============================================================

# Ruta donde están los archivos CSV del 2019 al 2025
DATA_DIR = "./modulos"

# Carpeta donde se guardarán los resultados
OUTPUT_DIR = "./outputs_p2"

# Crear la carpeta de salida si no existe
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Variables de marco y ubicación a conservar
KEEP_VARS = [
    'año',
    'mes',
    'conglome',
    'vivienda',
    'hogar',
    'ubigeo',
    'dominio',
    'estrato',
    'area',
    'result'
]

# Lista donde se almacenarán los resúmenes
summary_list = []

print("Configuración realizada correctamente.")
print(f"Carpeta de datos: {DATA_DIR}")
print(f"Carpeta de resultados: {OUTPUT_DIR}")

# %%
# ============================================================
# 3. FUNCIÓN PARA LEER LOS ARCHIVOS CSV
# ============================================================

def read_csv_auto_sep(file_path):
    """
    Detecta automáticamente si el delimitador del archivo
    es coma (,) o punto y coma (;).
    """
    
    with open(file_path, 'r', encoding='latin-1') as f:
        first_line = f.readline()
    
    # Detectar separador
    sep = ',' if first_line.count(',') > first_line.count(';') else ';'
    
    # Leer archivo
    return pd.read_csv(
        file_path,
        encoding='latin-1',
        sep=sep,
        low_memory=False,
        on_bad_lines='skip'
    )

print("Función read_csv_auto_sep() creada correctamente.")

# %%
# ============================================================
# 4. PROCESAMIENTO DE ENAHO - MÓDULO 1
#    PERÍODO: 2019 - 2025
# ============================================================

for year in range(2019, 2026):
    
    # Construir ruta del archivo
    file_path = os.path.join(
        DATA_DIR,
        f"enaho01-{year}-100.csv"
    )
    
    # Verificar si existe
    if os.path.exists(file_path):
        
        print(f"\nProcesando año {year}...")
        
        # Leer archivo
        df = read_csv_auto_sep(file_path)
        
        print(f"  Registros iniciales: {len(df):,}")
        
        # ----------------------------------------------------
        # Convertir columnas a minúsculas y limpiar espacios
        # ----------------------------------------------------
        df.columns = df.columns.str.lower().str.strip()
        
        # ----------------------------------------------------
        # Corregir nombres alterados por encoding
        # ----------------------------------------------------
        for col in list(df.columns):
            
            if col in ['a%30o', 'anio', 'a_o', 'aÃ±o']:
                df.rename(
                    columns={col: 'año'},
                    inplace=True
                )
        
        # ----------------------------------------------------
        # Corregir nombre de resultado
        # ----------------------------------------------------
        if 'resultado' in df.columns and 'result' not in df.columns:
            df.rename(
                columns={'resultado': 'result'},
                inplace=True
            )
        
        # ----------------------------------------------------
        # Si no existe año, utilizar el año del archivo
        # ----------------------------------------------------
        if 'año' not in df.columns:
            df['año'] = year
        
        # ----------------------------------------------------
        # Generar resumen porcentual de RESULT
        # ----------------------------------------------------
        if 'result' in df.columns:
            
            result_counts = (
                df['result']
                .value_counts(normalize=True)
                .reset_index()
            )
            
            result_counts.columns = [
                'result',
                'porcentaje'
            ]
            
            # Convertir a porcentaje
            result_counts['porcentaje'] = (
                result_counts['porcentaje'] * 100
            ).round(2)
            
            # Agregar año
            result_counts['año'] = year
            
            # Guardar en la lista
            summary_list.append(result_counts)
            
        else:
            print(
                f"  [!] Advertencia: "
                f"No se encontró 'result' en {year}"
            )
        
        # ----------------------------------------------------
        # Filtrar las columnas requeridas
        # ----------------------------------------------------
        valid_cols = [
            c for c in KEEP_VARS
            if c in df.columns
        ]
        
        df_filtered = df[valid_cols].copy()
        
        print(
            f"  Columnas conservadas: "
            f"{len(valid_cols)}"
        )
        
        # ----------------------------------------------------
        # Guardar archivo filtrado
        # ----------------------------------------------------
        output_filtered_path = os.path.join(
            OUTPUT_DIR,
            f"enaho_mod1_{year}_filtered.csv"
        )
        
        df_filtered.to_csv(
            output_filtered_path,
            index=False
        )
        
        print(
            f"  [✓] Guardado {year} correctamente."
        )
        
    else:
        print(
            f"\n  [X] No se encontró el archivo "
            f"para {year}: {file_path}"
        )

print("\n========================================")
print("PROCESAMIENTO FINALIZADO")
print("========================================")

# %%
# ============================================================
# 5. REVISAR RESÚMENES OBTENIDOS
# ============================================================

if summary_list:
    
    df_summary = pd.concat(
        summary_list,
        ignore_index=True
    )
    
    print("Resumen de resultados:")
    display(df_summary)
    
else:
    print("No se generaron resúmenes.")


# %%
# ============================================================
# 6. CUADRO HISTÓRICO DE RESULTADOS 2019 - 2025
# ============================================================

if summary_list:
    
    # Unir todos los resúmenes
    df_summary = pd.concat(
        summary_list,
        ignore_index=True
    )
    
    # Crear tabla dinámica
    table_pivot = (
        df_summary
        .pivot(
            index='result',
            columns='año',
            values='porcentaje'
        )
        .fillna(0)
    )
    
    # Mostrar tabla
    print("Cuadro histórico de porcentajes:")
    display(table_pivot)
    
    # Guardar CSV
    output_summary_path = os.path.join(
        OUTPUT_DIR,
        "porcentaje_result_2019_2025.csv"
    )
    
    table_pivot.to_csv(output_summary_path)
    
    print(
        "\n[✓] Cuadro "
        "'porcentaje_result_2019_2025.csv' "
        "guardado con éxito."
    )
    
else:
    print("No hay información para generar el cuadro.")


# ============================================================
# PREGUNTAS 
# ============================================================

# 1. ¿Cómo altera esto nuestro problema? ¿Cuáles son las variables que podemos utilizar?
#    Transforma el problema en un modelo de clasificación binaria (riesgo operativo)
#    para predecir la probabilidad de 'No Respuesta'. Solo podemos usar variables 
#    preexistentes de marco muestral y ubicación: 'ubigeo' (dep/prov), 'dominio' (región), 
#    'estrato'/'area' (urbano/rural) y 'mes' (trimestre).

# 2. Observa el módulo 2: ¿podemos utilizarlo?
#    No. El Módulo 2 registra datos demográficos obtenidos solo durante la entrevista. 
#    Si hay 'No Respuesta', dichos datos no se recolectan. Usarlo causaría 'data leakage' 
#    (fuga de datos), ya que la ausencia de información del Módulo 2 es consecuencia del target.


# ============================================================
# TRANSFORMANDO DATOS
# ============================================================

# ============================================================
# TRANSFORMACIÓN Y GENERACIÓN DE INDICADORES DE NO RESPUESTA
# ENAHO – MÓDULO 1 (2024–2025)
# ============================================================

# %%
# ============================================================
# 1. IMPORTAR LIBRERÍAS
# ============================================================

import os
import pandas as pd

print("Librerías cargadas correctamente.")

# %%
# ============================================================
# 2. CONFIGURACIÓN DE RUTAS Y AÑOS
# ============================================================

INPUT_DIR = "./outputs_p2"
OUTPUT_DIR = "./outputs_p2"

os.makedirs(OUTPUT_DIR, exist_ok=True)

YEARS = [2024, 2025]

print(f"Años a procesar: {YEARS}")
print(f"Carpeta de entrada: {INPUT_DIR}")
print(f"Carpeta de salida: {OUTPUT_DIR}")

# %%
# ============================================================
# 3. FUNCIÓN DE CLASIFICACIÓN DE REGIÓN NATURAL
# ============================================================

def map_region_natural(dominio):
    """
    Mapea el código de 'dominio' a la región natural correspondiente.
    """
    try:
        dom = int(float(dominio))
        if dom == 8:
            return 'Lima Metropolitana'
        elif dom in [1, 2, 3]:
            return 'Costa'
        elif dom in [4, 5, 6]:
            return 'Sierra'
        elif dom == 7:
            return 'Selva'
        else:
            return 'Otra'
    except (ValueError, TypeError):
        return 'Desconocido'

print("Función de clasificación creada correctamente.")

# %%
# ============================================================
# 4. TRANSFORMACIÓN Y GUARDADO DE DATOS ENAHO 2024–2025
# ============================================================

stats_list = []

for year in YEARS:
    input_file = os.path.join(INPUT_DIR, f"enaho_mod1_{year}_filtered.csv")
    
    if os.path.exists(input_file):
        print(f"\nProcesando transformaciones para el año {year}...")
        
        df = pd.read_csv(
            input_file,
            dtype={'ubigeo': str, 'estrato': str, 'dominio': str, 'mes': str},
            low_memory=False
        )
        
        # 1. Variable Target (No Respuesta: no es completa (1) ni incompleta (2))
        if 'result' in df.columns:
            res_num = pd.to_numeric(df['result'], errors='coerce')
            df['target'] = (~res_num.isin([1, 2])).astype(int)
        else:
            df['target'] = 0
            
        # 2. Departamento y Provincia a partir de Ubigeo
        if 'ubigeo' in df.columns:
            df['ubigeo_clean'] = (
                df['ubigeo']
                .astype(str)
                .str.split('.')
                .str[0]
                .str.zfill(6)
            )
            df['departamento'] = df['ubigeo_clean'].str[:2]
            df['provincia'] = df['ubigeo_clean'].str[:4]
        else:
            df['departamento'] = '00'
            df['provincia'] = '0000'
            
        # 3. Urbano y Rural a partir de Estrato (Urbano <= 5, Rural >= 6)
        if 'estrato' in df.columns:
            estrato_num = pd.to_numeric(df['estrato'], errors='coerce')
            df['urbano'] = (estrato_num <= 5).astype(int)
            df['rural'] = (estrato_num >= 6).astype(int)
        else:
            df['urbano'] = 0
            df['rural'] = 0
            
        df['area_cat'] = df['urbano'].map({1: 'Urbano', 0: 'Rural'})
        
        # 4. Región Natural a partir de Dominio
        if 'dominio' in df.columns:
            df['region_natural'] = df['dominio'].apply(map_region_natural)
        else:
            df['region_natural'] = 'Desconocido'
            
        # 5. Variables temporales y discretización explícita
        if 'mes' in df.columns:
            df['mes_num'] = pd.to_numeric(df['mes'], errors='coerce').fillna(0).astype(int)
            df['trimestre'] = ((df['mes_num'] - 1) // 3 + 1).clip(lower=1, upper=4)
        else:
            df['mes_num'] = 0
            df['trimestre'] = 0
            
        # Discretización (Códigos numéricos para variables categóricas)
        df['departamento_code'] = pd.to_numeric(df['departamento'], errors='coerce').fillna(0).astype(int)
        df['provincia_code'] = pd.to_numeric(df['provincia'], errors='coerce').fillna(0).astype(int)
        df['dominio_code'] = pd.to_numeric(df['dominio'], errors='coerce').fillna(0).astype(int)
        df['region_natural_code'] = df['region_natural'].astype('category').cat.codes
        
        # Guardar DataFrame transformado
        output_trans_path = os.path.join(OUTPUT_DIR, f"enaho_mod1_{year}_transformed.csv")
        
        cols_to_drop = [c for c in ['ubigeo_clean'] if c in df.columns]
        df_to_save = df.drop(columns=cols_to_drop)
        
        df_to_save.to_csv(output_trans_path, index=False)
        print(f"  [✓] Archivo {year} transformado y guardado.")
        
        # ----------------------------------------------------
        # 6. ESTADÍSTICAS AGREGADAS
        # ----------------------------------------------------
        for groupby_col in ['region_natural', 'area_cat', 'trimestre', 'departamento']:
            if groupby_col in df.columns:
                agg_df = (
                    df.groupby(groupby_col, observed=False)['target']
                    .agg(
                        total_hogares='count',
                        no_respuesta_count='sum',
                        tasa_no_respuesta_pct=lambda x: round(x.mean() * 100, 2)
                    )
                    .reset_index()
                )
                
                agg_df['variable_agrupación'] = groupby_col
                agg_df.rename(columns={groupby_col: 'categoria'}, inplace=True)
                agg_df['año'] = year
                
                stats_list.append(agg_df)
    else:
        print(f"  [X] No se encontró el archivo de entrada para {year}: {input_file}")

# %%
# ============================================================
# 5. CONSOLIDACIÓN DE ESTADÍSTICAS AGREGADAS
# ============================================================

if stats_list:
    df_stats_all = pd.concat(stats_list, ignore_index=True)
    stats_output_path = os.path.join(OUTPUT_DIR, "estadisticas_agregadas_no_respuesta.csv")
    df_stats_all.to_csv(stats_output_path, index=False)
    
    print("\n[✓] Estadísticas agregadas guardadas en:")
    print(stats_output_path)
    print("\nPrimeros registros:")
    display(df_stats_all.head())
else:
    print("No se generaron estadísticas agregadas.")


