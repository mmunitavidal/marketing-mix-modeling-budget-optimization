# Marketing Mix Modeling & Budget Optimization

Proyecto de Marketing Analytics enfocado en analizar la relación entre actividad de medios, ventas y oportunidades de optimización de presupuesto. Incluye análisis exploratorio, construcción de KPIs, modelado predictivo con Ridge Regression e interpretación de canales para generar recomendaciones accionables de negocio.

---

## Tabla de contenidos

- [Business context](#business-context)
- [Objetivo](#objetivo)
- [Dataset](#dataset)
- [Herramientas](#herramientas)
- [Metodología](#metodología)
- [Resultados principales](#resultados-principales)
- [Recomendaciones](#recomendaciones)
- [Dashboard](#dashboard)
- [Visualizaciones](#visualizaciones)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Cómo ejecutar el proyecto](#cómo-ejecutar-el-proyecto)

---

## Business context

Este proyecto simula un escenario real donde un equipo de Marketing y Business Intelligence necesita evaluar qué canales de marketing están más asociados al desempeño comercial y cómo priorizar la inversión futura.

El análisis se orienta a responder preguntas como:

- ¿Qué canales presentan mayor relación con ventas?
- ¿Existen efectos rezagados de la actividad de medios?
- ¿Qué variables ayudan a predecir ventas semanales?
- ¿Dónde conviene profundizar la inversión o realizar nuevos experimentos?

> Nota: el dataset contiene métricas de actividad como vistas e impresiones. Aunque el nombre del dataset hace referencia a media spend, no incluye costos monetarios por canal; por eso, las variables se utilizan como proxies de presión/inversión de marketing.

---

## Objetivo

- Analizar el comportamiento semanal de ventas y actividad de medios.
- Identificar canales con mayor asociación estadística con ventas.
- Construir variables de rezago y medias móviles para capturar efectos diferidos.
- Entrenar un modelo predictivo para estimar ventas.
- Traducir resultados técnicos en recomendaciones de marketing y BI.

---

## Dataset

Dataset utilizado: **Sample Media Spend Data** de Kaggle.

Características principales del archivo utilizado:

- Filas: **3,051**
- Columnas: **10**
- Divisiones: **26**
- Rango temporal: **2018-01-06 a 2020-02-29**
- Variable objetivo: **Sales**
- Variables de medios: Paid Views, Organic Views, Google Impressions, Email Impressions, Facebook Impressions y Affiliate Impressions

---

## Herramientas

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Jupyter Notebook
- Power BI / Tableau para dashboard ejecutivo

---

## Metodología

### 1. Limpieza y validación

- Conversión de fechas.
- Revisión de estructura y tipos de datos.
- Validación de nulos.
- Revisión de rango temporal y divisiones.

### 2. Exploratory Data Analysis

- Evolución semanal de ventas.
- Distribución de actividad por canal.
- Correlación entre canales y ventas.
- Comparación de desempeño por división.

### 3. Feature engineering

- Variables de calendario: año, mes, trimestre y semana.
- Rezagos por canal: lag 1 y lag 2.
- Medias móviles de 4 semanas.
- Transformación logarítmica para estabilizar escala.

### 4. Modelo predictivo

Se entrenó un modelo **Ridge Regression** para predecir ventas semanales utilizando:

- Métricas actuales de medios.
- Variables rezagadas.
- Medias móviles.
- Variables de estacionalidad.
- Efectos por división.

Métricas obtenidas en test:

| Métrica | Resultado |
|---|---:|
| MAE | 90,962 |
| RMSE | 188,880 |
| R² ventas | 0.71 |
| MAPE | 26.5% |
| R² log ventas | 0.78 |

### 5. Interpretación de canales

Para facilitar lectura ejecutiva, se entrenó un modelo simplificado con variables actuales por canal. Esto permite comparar señales relativas, sin interpretar causalidad directa.

---

## Resultados principales

- **Google Impressions**, **Facebook Impressions** y **Email Impressions** presentan las correlaciones más altas con ventas.
- El modelo con rezagos y medias móviles alcanzó un **R² de 0.71** sobre ventas en el conjunto de test.
- La inclusión de rezagos permite representar posibles efectos diferidos de campañas.
- Email muestra una señal relevante en el modelo simplificado, lo que sugiere revisar oportunidades de automatización, segmentación y frecuencia.
- Algunos canales muestran señales débiles o negativas en el modelo simplificado, lo que puede indicar saturación, multicolinealidad o diferencias de performance por división.

---

## Recomendaciones

- Priorizar análisis más profundo en canales con alta asociación con ventas: Google, Facebook y Email.
- Evaluar redistribución gradual de presupuesto hacia canales con mejor señal, evitando decisiones abruptas basadas solo en correlación.
- Diseñar experimentos incrementales por división o geografía para validar causalidad.
- Monitorear KPIs semanales en dashboard: ventas, actividad por canal, correlación, contribución estimada y error del modelo.
- Complementar el dataset con costos reales por canal para calcular ROAS, CPA y rentabilidad incremental.

---

## Dashboard

El dashboard sugerido se estructura en tres vistas:

1. **Executive Overview**
   - Total Sales
   - Actividad total de medios
   - Divisiones analizadas
   - R² del modelo
   - Tendencia semanal de ventas

2. **Channel Performance**
   - Correlación por canal
   - Evolución semanal por canal
   - Ranking de señales del modelo

3. **Budget Optimization**
   - Canales prioritarios
   - Canales a revisar
   - Próximos experimentos recomendados

---

## Visualizaciones

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

### Weekly Sales Trend

![Weekly Sales Trend](screenshots/sales_trend.png)

### Media-Sales Correlation

![Channel Correlation](screenshots/channel_correlation.png)

### Model Coefficients

![Model Coefficients](screenshots/model_coefficients.png)

### Actual vs Predicted Sales

![Actual vs Predicted](screenshots/actual_vs_predicted.png)

---

## Estructura del repositorio

```bash
├── notebooks/
│   └── 01_media_mix_modeling_analysis.ipynb
├── presentation/
│   └── presentation_outline.md
├── dashboard/
│   └── README.md
├── data/
│   ├── raw/
│   │   └── Sample Media Spend Data.csv
│   └── processed/
│       ├── weekly_media_sales.csv
│       ├── correlation_with_sales.csv
│       ├── model_channel_coefficients.csv
│       └── model_metrics.csv
├── screenshots/
│   ├── dashboard_overview.png
│   ├── sales_trend.png
│   ├── channel_correlation.png
│   ├── model_coefficients.png
│   └── actual_vs_predicted.png
├── scripts/
│   └── media_mix_analysis.py
├── requirements.txt
├── .gitignore
└── README.md
```


> La carpeta `scripts/` contiene el archivo Python reproducible del análisis. Es decir, permite ejecutar el flujo principal sin abrir el notebook. Antes se llamaba `src`, que suele significar “source code”, pero la renombré a `scripts` para que sea más claro en tu repositorio.

---

## Cómo ejecutar el proyecto

1. Clonar el repositorio:

```bash
git clone https://github.com/mmunitavidal/marketing-mix-modeling-budget-optimization.git
cd marketing-mix-modeling-budget-optimization
```

2. Crear entorno virtual:

```bash
python -m venv .venv
```

3. Activar entorno virtual:

```bash
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

4. Instalar dependencias:

```bash
pip install -r requirements.txt
```

5. Ejecutar notebook:

```bash
jupyter notebook notebooks/01_media_mix_modeling_analysis.ipynb
```

6. Ejecutar script reproducible:

```bash
python scripts/media_mix_analysis.py
```

---

## Limitaciones

- El dataset no incluye inversión monetaria real por canal.
- Las relaciones identificadas no deben interpretarse como causalidad.
- Los canales pueden presentar multicolinealidad.
- Para una optimización presupuestaria completa se requieren costos, margen, calendario promocional y variables externas.

---

## Próximos pasos

- Incorporar costos reales para calcular ROAS y CPA.
- Aplicar modelos con saturación/adstock para Marketing Mix Modeling avanzado.
- Crear dashboard interactivo en Power BI o Tableau.
- Diseñar experimentos incrementales para validar impacto causal por canal.
