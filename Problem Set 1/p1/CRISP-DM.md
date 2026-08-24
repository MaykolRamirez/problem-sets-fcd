  import os

  # Análisis Comparativo de Metodologías en Ciencia de Datos CRISP-DM
  ---

  ## Tabla de Contenidos

  - [1. Introducción](#1-introducción-y-contexto)
  - [2. Marcos Teóricos y Plataforma de Estudio](#2-marcos-teóricos-y-plataforma-de-estudio)
    - [2.1. El Modelo CRISP-DM (Wirth, 2000)](#21-el-modelo-crisp-dm-wirth-2000)
    - [2.2. Data Science Trajectories (DST) (Martínez-Plumed et al., 2019)](#22-data-science-trajectories-dst-martínez-plumed-et-al-2019)
    - [2.3. La Plataforma Michelangelo de Uber (2017–2024)](#23-la-plataforma-michelangelo-de-uber-20172024)
  - [3. Mapeo Comparativo: CRISP-DM vs. DST en Michelangelo](#3-mapeo-comparativo-crisp-dm-vs-dst-en-michelangelo)
    - [3.1. Capacidades de Michelangelo Encajadas en CRISP-DM](#31-capacidades-de-michelangelo-encajadas-en-crisp-dm)
    - [3.2. Capacidades de Michelangelo que Requieren la Perspectiva DST](#32-capacidades-de-michelangelo-que-requieren-la-perspectiva-dst)
  - [4. Cuadro Sintético Comparativo](#4-cuadro-sintético-comparativo)
  - [5. Referencias Bibliográficas](#5-referencias-bibliográficas)

  ---

  ## 1. Introducción

  Durante las últimas dos décadas, el desarrollo de soluciones analíticas ha evolucionado de manera exponencial. En sus inicios, las organizaciones abordaban los problemas de extracción de conocimiento mediante proyectos de **Minería de Datos** (*Data Mining*), estructurados de manera lineal y enfocados en conjuntos de datos estáticos almacenados en bases de datos relacionales o almacenes de datos (*Data Warehouses*). El marco metodológico dominante para guiar estos proyectos fue **CRISP-DM** (*Cross-Industry Standard Process for Data Mining*), concebido a finales de los noventa (Wirth, 2000).

  Sin embargo, la llegada de la era de la **Ciencia de Datos** (*Data Science*) y, más recientemente, el auge de la **Inteligencia Artificial Generativa** (*GenAI*) y los **Modelos de Lenguaje Gran Escala** (*LLMs*), han transformado drásticamente la naturaleza del trabajo analítico. Los proyectos modernos no siempre parten de un objetivo de negocio estático; frecuentemente se caracterizan por una exploración iterativa y abierta de grandes volúmenes de datos no estructurados, y por la necesidad de desplegar e inferir modelos de Machine Learning (ML) en tiempo real con arquitecturas distribuídas.

  El presente documento realiza un análisis comparativo y conceptual entre el estándar clásico **CRISP-DM** (Wirth, 2000) y el marco extendido de **Data Science Trajectories (DST)** propuesto por Martínez-Plumed et al. (2019). Para contextualizar esta discusión teórica en un entorno industrial real a escala masiva, se toma como caso de estudio la evolución técnica de **Michelangelo**, la plataforma interna de producción de Machine Learning e Inteligencia Artificial de **Uber Technologies, Inc.** a lo largo del periodo 2017–2024 (Wang et al., 2024).

  ---

  ## 2. Marcos Teóricos y Plataforma de Estudio

  ### 2.1. El Modelo CRISP-DM (Wirth, 2000)

  El modelo CRISP-DM organiza el ciclo de vida de un proyecto de minería de datos en una estructura jerárquica compuesta por fases, tareas generales, tareas específicas e instancias de proceso. Sus seis fases interconectadas son:

  1. **Business Understanding (Comprensión del Negocio):** Enfocada en comprender los objetivos y requisitos del proyecto desde una perspectiva empresarial, convirtiendo este conocimiento en una definición de problema de minería de datos y un plan preliminar.
  2. **Data Understanding (Comprensión de los Datos):** Comienza con la recolección inicial de datos y avanza para familiarizarse con ellos, identificar problemas de calidad, descubrir primeras percepciones o detectar subconjuntos interesantes.
  3. **Data Preparation (Preparación de los Datos):** Cubre todas las actividades para construir el conjunto de datos final (materia prima que se alimentará a las herramientas de modelado) a partir de los datos crudos iniciales. Incluye selección, limpieza, transformación y formateo.
  4. **Modeling (Modelado):** Selección y aplicación de diversas técnicas de modelado, optimizando sus parámetros a valores óptimos. Típicamente, hay varias técnicas para el mismo tipo de problema de minería de datos.
  5. **Evaluation (Evaluación):** Antes de proceder al despliegue final del modelo, es vital evaluar minuciosamente el modelo y revisar los pasos ejecutados para construirlo, asegurando que logre adecuadamente los objetivos de negocio.
  6. **Deployment (Despliegue):** La creación del modelo no es el final del proyecto. Los conocimientos alcanzados deben ser organizados y presentados de forma que el cliente pueda usarlos (desde reportes simples hasta la puesta en producción de un proceso de inferencia).

  ---

  ### 2.2. Data Science Trajectories (DST) (Martínez-Plumed et al., 2019)

  Martínez-Plumed et al. (2019) argumentan que CRISP-DM es inadecuado para la Ciencia de Datos moderna, ya que esta última es inherentemente *Data-Driven* (orientada a los datos) y *Exploratory* (exploratoria). Los científicos de datos modernos a menudo comienzan inspeccionando repositorios masivos sin una pregunta de negocio prediseñada, o iteran entre la infraestructura de datos y la creación de prototipos.

  El marco **DST** extiende a CRISP-DM mediante la incorporación de un espacio multidimensional de **Trayectorias**, compuesto por tres familias de actividades:

  * **Actividades Orientadas a Objetivos (CRISP-DM Activities):** Mantiene las 6 fases tradicionales cuando el proyecto requiere responder a un problema específico.
  * **Actividades Exploratorias (Exploratory Activities):**
    * *Goal Exploration:* Descubrimiento de qué problemas de negocio pueden ser resueltos dadas las capacidades analíticas existentes.
    * *Data Source Exploration:* Búsqueda y análisis exploratorio de nuevas fuentes de datos (internas o externas).
    * *Data Value Exploration:* Evaluación del valor financiero, analítico o predictivo potencial de un conjunto de datos antes de comprometer recursos.
    * *Result Exploration:* Explotación de resultados no anticipados generados por modelos existentes.
    * *Narrative Exploration:* Contar historias (*Data Storytelling*) y comunicar hallazgos a los interesados.
    * *Product Exploration:* Creación de prototipos analíticos y nuevos productos impulsados por datos sin un requerimiento inicial explícito.
  * **Actividades de Gestión e Infraestructura de Datos (Data Management / Core Activities):**
    * *Data Acquisition:* Ingesta continua y captura de fuentes complejas en tiempo real.
    * *Data Simulation:* Generación de datos sintéticos o simulación de entornos para entrenamiento.
    * *Data Architecting:* Diseño de tuberías (*pipelines*), lagos de datos (*data lakes*), tiendas de características (*feature stores*) y arquitecturas de cómputo distribuido.
    * *Data Release:* Publicación, gobernanza, versionado y distribución segura de datos procesados y características para su reutilización organizacional.

  ---

  ### 2.3. La Plataforma Michelangelo de Uber (2017–2024)

  **Michelangelo** es la infraestructura central de Machine Learning de Uber, diseñada para democratizar la IA y soportar el ciclo de vida completo de modelos a escala global (millones de predicciones por segundo con latencias de milisegundos). Su evolución histórica se divide en tres eras clave (Wang et al., 2024):

  1. **Michelangelo 1.0 (2016–2019 - Era Predictiva Tradicional):**
    * Enfocado en modelos de aprendizaje supervisado sobre datos tabulares (XGBoost, Regresión Logística).
    * Creación del primer *Feature Store* de la industria (**Palette**) para centralizar y compartir variables en tiempo real y diferido (*batch*).
    * Estandarización de canalizaciones de entrenamiento y servido mediante Spark y C++.

  2. **Michelangelo 2.0 (2019–2023 - Era de Deep Learning y Escala):**
    * Transición hacia redes neuronales profundas (*Deep Learning*) en visión por computadora, procesamiento de lenguaje natural y aprendizaje por refuerzo.
    * Introducción de **Horovod** y **Ray** para entrenamiento distribuido de alto rendimiento.
    * Sistema de gobernanza institucional: **Project Tiering System** (clasificación de proyectos según criticidad para el negocio, e.g., Tier-1 para estimación de llegada - ETA, precios dinámicos y detección de fraudes) y **Model Excellence Score (MES)** para evaluar la madurez de ingeniería de cada modelo.
    * Paradigma *Model Iteration as Code* mediante **Project Canvas**, unificando entornos de desarrollo (**MA Studio**).

  3. **Generative AI & LLMOps Era (2023–Presente):**
    * Integración de la plataforma de IA Generativa mediante **GenAI Gateway**.
    * Soporte para ajuste fino (*fine-tuning*) distribuido de modelos de lenguaje de código abierto (Llama, Mistral) usando *Ray* y *DeepSpeed*.
    * Desarrollo de herramientas especializadas: *Prompt Engineering Toolkit*, *LLM Evaluation Framework* y *Policy Guardrails* para seguridad y cumplimiento de privacidad (redacción automática de PII).

  ---

  ## 3. Mapeo Comparativo: CRISP-DM vs. DST en Michelangelo

  ### 3.1. Capacidades de Michelangelo Encajadas en CRISP-DM

  Aquellos módulos de Michelangelo orientados al desarrollo puntual de un modelo predictivo con metas de negocio definidas se alinean con las fases clásicas de CRISP-DM:
  * **Business Understanding:** El *Project Tiering System* exige definir el impacto económico y operativo antes de iniciar el desarrollo. Los criterios del *Model Excellence Score (MES)* establecen Acuerdos de Nivel de Servicio (SLAs) de precisión alineados al objetivo comercial.
  * **Data Understanding:** El catálogo de *Palette* permite consultar estadísticas, distribuciones y cobertura de características existentes. La herramienta **Manifold** permite inspeccionar de forma visual los errores y las distribuciones de las variables de entrada.
  * **Data Preparation:** La transformación de características se ejecuta mediante pipelines de Apache Spark para el procesamiento por lotes y se compila en representaciones nativas (TorchScript/C++) para garantizar la concordancia exacta entre el entrenamiento y el servido (*no training-serving skew*).
  * **Modeling:** Motores de entrenamiento distribuido sobre clústeres de GPUs/CPUs ejecutando XGBoost, PyTorch y TensorFlow, complementados con **MA Assistant (MAA)** para la búsqueda automática de hiperparámetros.
  * **Evaluation:** Informes automatizados con curvas ROC, matrices de confusión, métricas de error (RMSE, MAE) y el *LLM Evaluation Framework* para comparar salidas de modelos generativos.
  * **Deployment:** Despliegue en contenedores optimizados (**Online Prediction Services**) con políticas de actualización sin tiempo de parada (*zero-downtime rollouts*) y soporte de inferencia de ultra baja latencia.

  ---

  ### 3.2. Capacidades de Michelangelo que Requieren la Perspectiva DST

  CRISP-DM resulta insuficiente para capturar la complejidad de la infraestructura continua, la gobernanza y la naturaleza exploratoria de Michelangelo. Estas capacidades encuentran una explicación completa bajo el marco **DST**:

  #### A. Actividades de Gestión de Datos (Data Management Activities)
  En CRISP-DM, los datos son un recurso pasivo dentro de un proyecto individual. En Michelangelo, la infraestructura de datos es un activo continuo de la empresa:
  * **Data Architecting:** Michelangelo abarca la arquitectura de tres planos fundamentales (*Control Plane*, *Offline Data Plane*, *Online Data Plane*), la orquestación distribuida mediante Kubernetes y Ray, y la gestión del código de modelos en un repositorio unificado (*ML Monorepo*).
  * **Data Acquisition & Real-time Ingestion:** Captura ininterrumpida de flujos de eventos de alta velocidad (telemetría de la app, coordenadas GPS, solicitudes de viajes) procesados mediante Apache Kafka y Flink.
  * **Data Release & Feature Sharing:** **Palette Feature Store** actúa como un mecanismo formal de *Data Release*. Permite que un equipo de ingenieros publique una variable (e.g., *tasa de cancelación del conductor en los últimos 15 min*) para que decenas de otros equipos la consuman en sus propios modelos sin duplicar cómputo.

  #### B. Actividades Exploratorias (Exploratory Activities)
  * **Data Source & Data Value Exploration:** El catálogo de características y la integración con repositorios de modelos (*Hugging Face Hub*) permiten a los analistas explorar qué datos o modelos preentrenados existen en la organización y calcular su utilidad antes de definir un proyecto formal.
  * **Product Exploration:** El desarrollo de la infraestructura para IA Generativa (*GenAI Gateway*) no nació de una única solicitud de negocio, sino como una exploración de plataforma para habilitar decenas de prototipos (asistentes para atención al cliente, asistentes de código interno, resúmenes automáticos).
  * **Narrative Exploration & Result Exploration:** La herramienta **Manifold** permite explorar los resultados de las predicciones a través de múltiples segmentos de usuarios para descubrir patrones no anticipados y explicabilidad (*Data Storytelling*).

  #### C. Gobernanza, MLOps e Iteración Continua
  * **Gobernanza y Ética (*GenAI Gateway*):** La redacción automática de Información de Identificación Personal (PII Redaction), los límites presupuestarios (*rate-limiting/cost control*) y las barreras de seguridad (*Policy Guardrails*) son procesos continuos que el modelo DST categoriza en el entorno del ecosistema de ciencia de datos, omitidos en CRISP-DM.
  * **MLOps y CI/CD Continuo:** La entrega del modelo no es un evento final (*Deployment*). En Michelangelo, la actualización de modelos es un ciclo automatizado continuo impulsado por *Project Canvas* y flujos de reentrenamiento programados.

  ---

  ## 4. Cuadro Sintético Comparativo

  A continuación se presenta la matriz comparativa que sintetiza el alcance de ambos marcos teóricos respecto a los componentes reales de la plataforma Michelangelo de Uber:

  | Dimensión / Componente de Michelangelo | Cubierto por CRISP-DM (Wirth, 2000) | Requiere DST (Martínez-Plumed et al., 2019) | Justificación e Impacto en la Plataforma de Uber |
  | :--- | :---: | :---: | :--- |
  | **Definición de Métricas de Negocio y SLAs** | **Sí** | No | Corresponde a la fase de *Business Understanding* y al *Project Tiering System*. |
  | **Entrenamiento de Modelos Tabulares y DL** | **Sí** | No | Fases clásicas de *Modeling* utilizando Horovod, PyTorch y XGBoost. |
  | **Evaluación Offline de Métricas (AUC/RMSE)** | **Sí** | No | Fase de *Evaluation* integrada en reportes automáticos pre-despliegue. |
  | **Servido de Inferencia en Tiempo Real (OPS)** | **Sí** | No | Fase de *Deployment* mediante contenedores y Triton Inference Server. |
  | **Gestión y Reutilización de Datos (Palette)** | No | **Sí** | Representa actividades de **Data Architecting** y **Data Release** a nivel organizacional. |
  | **Ingesta Masiva de Flujos (Kafka/Flink)** | No | **Sí** | Corresponde a la actividad de **Data Acquisition** continua. |
  | **Plataforma GenAI y Prototipado de LLMs** | No | **Sí** | Impulsado por **Product Exploration** y **Data Value Exploration**. |
  | **Explicabilidad Visual y Diagnóstico (Manifold)** | Parcial | **Sí** | Involucra **Narrative Exploration** y **Result Exploration**. |
  | **Control de Privacidad, PII y Guardrails** | No | **Sí** | Actividades de gobernanza y seguridad de datos integradas en el ecosistema DST. |
  | **Ciclo de Vida MLOps y CI/CD (Project Canvas)** | No | **Sí** | Supera la visión estática de CRISP-DM mediante ciclos de ingeniería de software continuos. |

  ---

  ## 5. Referencias Bibliográficas

  * **Hermann, J., & Del Balso, M.** (2017). *Meet Michelangelo: Uber’s Machine Learning Platform*. Uber Engineering Blog. https://www.uber.com/pe/en/blog/michelangelo-machine-learning-platform/
  * **Martínez-Plumed, F., Contreras-Ochando, L., Ferri, C., Hernández-Orallo, J., Kull, M., Lachiche, N., Ramírez-Quintana, M. J., & Flach, P.** (2019). *CRISP-DM Twenty Years Later: From Data Mining Processes to Data Science Trajectories*. IEEE Transactions on Knowledge and Data Engineering, 33(8), 3048–3061. https://doi.org/10.1109/TKDE.2019.2962680
  * **Wang, K., Chen, E., & Cai, M.** (2024). *From Predictive to Generative – How Michelangelo Accelerates Uber’s AI Journey*. Uber Engineering Blog. https://www.uber.com/pe/en/blog/from-predictive-to-generative-ai/
  * **Wirth, R., & Hipp, J.** (2000). *CRISP-DM: Towards a standard process model for data mining*. Proceedings of the 4th International Conference on the Practical Applications of Knowledge Discovery and Data Mining (PAKDD), 29–39. https://cs.unibo.it/~danilo.montesi/CBD/Beatriz/10.1.1.198.5133.pdf