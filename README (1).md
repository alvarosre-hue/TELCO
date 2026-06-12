# 📊 Análisis Exploratorio de Datos - TelcoCustomerChurn

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📋 Descripción del Proyecto

Este proyecto desarrolla una **aplicación interactiva construida en Python con Streamlit** para realizar análisis exploratorio de datos (EDA) del dataset **TelcoCustomerChurn.csv**. 

El objetivo principal es **analizar, limpiar, transformar y visualizar los datos** para identificar patrones asociados a la fuga de clientes en una empresa de telecomunicaciones, aplicando de manera integrada los conocimientos adquiridos en la especialización Python for Analytics.

### 🎯 Objetivos Específicos

- ✅ Desarrollar una aplicación funcional y escalable con Streamlit
- ✅ Aplicar conceptos de Variables, Funciones, POO y Pandas
- ✅ Implementar análisis estadísticos descriptivos completos
- ✅ Crear visualizaciones claras y profesionales
- ✅ Diseñar una interfaz intuitiva y bien estructurada
- ✅ Proporcionar insights accionables sobre la deserción de clientes

---

## 📊 Dataset

**Archivo:** `TelcoCustomerChurn.csv`

### Características:
- **7,043 registros** de clientes
- **21 variables** (numéricas y categóricas)
- **Variable objetivo:** Churn (Yes/No)

### Variables Principales:

| Variable | Tipo | Descripción |
|----------|------|-------------|
| customerID | Categórica | Identificador único del cliente |
| tenure | Numérica | Meses de permanencia |
| MonthlyCharges | Numérica | Cargo mensual ($) |
| TotalCharges | Numérica | Cargo total acumulado ($) |
| Churn | Categórica | Estado de abandono (Yes/No) |
| Contract | Categórica | Tipo de contrato |
| InternetService | Categórica | Tipo de servicio de internet |
| TechSupport | Categórica | Soporte técnico |
| OnlineSecurity | Categórica | Seguridad en línea |

---

## 🚀 Características de la Aplicación

### Módulo 1: Home (Inicio)
- Presentación del proyecto
- Información del autor y contexto
- Descripción de tecnologías utilizadas
- Contexto del negocio (problema de churn)

### Módulo 2: Carga de Dataset
- Carga dinámica de archivos CSV
- Validación de datos
- Vista previa del dataset
- Información de dimensiones

### Módulo 3: Análisis Exploratorio (EDA)

#### 10 Ítems de Análisis Incluidos:

1. **Información General del Dataset**
   - Estructura y tipos de datos
   - Conteo de valores nulos
   - Uso de memoria

2. **Clasificación de Variables**
   - Identificación de variables numéricas
   - Identificación de variables categóricas
   - Función personalizada implementada

3. **Estadísticas Descriptivas**
   - Media, Mediana, Moda
   - Desviación estándar
   - Cuartiles (Min, Q1, Q3, Max)

4. **Análisis de Valores Faltantes**
   - Conteo de valores nulos
   - Visualización de distribución
   - Análisis de completitud

5. **Distribución de Variables Numéricas**
   - Histogramas interactivos
   - Selección dinámica de variables
   - Interpretación visual

6. **Análisis de Variables Categóricas**
   - Gráficos de barras
   - Tabla de conteos
   - Análisis de proporciones

7. **Análisis Bivariado (Numérico vs Categórico)**
   - Boxplots por categorías
   - Comparación de distribuciones
   - Análisis de variación

8. **Análisis Bivariado (Categórico vs Categórico)**
   - Tablas cruzadas
   - Gráficos de barras agrupadas
   - Análisis de asociaciones

9. **Análisis Dinámico con Parámetros**
   - Selectbox y multiselect interactivos
   - Análisis personalizado
   - Comparación por Churn

10. **Hallazgos Clave**
    - Métricas principales
    - Insights y patrones identificados
    - Recomendaciones de toma de decisiones

---

## 🛠️ Requisitos Técnicos

### Requisitos Previos:
- Python 3.8 o superior
- pip (gestor de paquetes)
- Git (opcional)

### Librerías Principales:
```
streamlit==1.28.1
pandas==2.0.3
numpy==1.24.3
matplotlib==3.7.2
seaborn==0.12.2
scikit-learn==1.3.0
```

---

## 📥 Instalación y Ejecución

### 1️⃣ Clonar el Repositorio
```bash
git clone https://github.com/usuario/telco-churn-eda.git
cd telco-churn-eda
```

### 2️⃣ Crear Entorno Virtual (Recomendado)
```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# En macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Instalar Dependencias
```bash
pip install -r requirements.txt
```

### 4️⃣ Ejecutar la Aplicación
```bash
streamlit run app.py
```

La aplicación se abrirá en tu navegador en `http://localhost:8501`

---

## 📁 Estructura del Proyecto

```
telco-churn-eda/
│
├── app.py                      # Aplicación principal de Streamlit
├── requirements.txt            # Dependencias del proyecto
├── README.md                   # Este archivo
├── TelcoCustomerChurn.csv      # Dataset principal
│
└── docs/
    └── analysis_report.pdf     # Reporte de análisis (opcional)
```

---

## 🎨 Características Técnicas Implementadas

### Programación Orientada a Objetos
```python
class DataAnalyzer:
    """Clase para encapsular análisis de datos"""
    - Método para clasificar variables
    - Método para estadísticas descriptivas
    - Método para análisis de valores faltantes
```

### Widgets Streamlit Utilizados
- `st.sidebar` - Menú de navegación lateral
- `st.tabs` - Organizador de contenido
- `st.columns` - Distribución en columnas
- `st.selectbox` - Selector único
- `st.multiselect` - Selector múltiple
- `st.slider` - Controles deslizantes
- `st.checkbox` - Casillas de verificación
- `st.file_uploader` - Cargador de archivos
- `st.metric` - Indicadores de métricas
- `st.dataframe` - Visualización de tablas

### Conceptos Estadísticos Aplicados
- **Media y Mediana:** Medidas de tendencia central
- **Desviación Estándar:** Medida de dispersión
- **Distribuciones:** Histogramas y análisis de forma
- **Comparación de Grupos:** Análisis bivariado
- **Proporcionies:** Tasas y porcentajes

### Visualizaciones
- Histogramas con Matplotlib
- Gráficos de barras con Seaborn
- Boxplots para comparaciones
- Tablas cruzadas (crosstab)
- Métricas con Streamlit

---

## 🔍 Hallazgos Principales

### 📊 Análisis Clave:

1. **Tasa de Churn Global**
   - Aproximadamente 26-27% de los clientes han abandonado
   - Enfoque en retención de nuevos clientes

2. **Impacto del Contrato**
   - Contratos mes a mes: Mayor churn (~42%)
   - Contratos bianuales: Menor churn (~3%)
   - Acción recomendada: Incentivar contratos a largo plazo

3. **Influencia del Tenure**
   - Riesgo alto en primeros 6 meses
   - Clientes con >36 meses presentan baja tasa de churn
   - Acción recomendada: Programa de retención temprana

4. **Tipo de Servicio de Internet**
   - Fiber Optic: 41.9% de churn
   - DSL: 19.1% de churn
   - Acción recomendada: Mejorar calidad de Fiber Optic

5. **Servicios Adicionales**
   - Clientes con 3+ servicios: 17% churn
   - Clientes sin servicios: 45% churn
   - Acción recomendada: Promocionar servicios complementarios

---

## 💡 Recomendaciones de Negocio

### Estrategia de Retención (Basada en EDA)

1. **Retención Temprana (0-6 meses)**
   - Programa de onboarding personalizado
   - Seguimiento proactivo
   - Ofertas especiales de fidelización

2. **Mejora de Servicios**
   - Optimizar calidad de Fiber Optic
   - Mejorar TechSupport
   - Integrar más servicios de seguridad

3. **Estrategia de Contratos**
   - Ofrecer descuentos por contratos a largo plazo
   - Reducir costo inicial de proyectos

4. **Personalización**
   - Segmentación por perfil de cliente
   - Ofertas basadas en comportamiento
   - Programas de lealtad

---

## 🧪 Pruebas Sugeridas

### Para Verificar el Funcionamiento:

1. **Módulo Home**
   - Verificar visualización de información
   - Confirmar datos del autor

2. **Carga de Dataset**
   - Cargar TelcoCustomerChurn.csv
   - Validar dimensiones (7043 filas, 21 columnas)

3. **Análisis EDA**
   - Revisar cada tab de análisis
   - Interactuar con selectores
   - Generar diferentes visualizaciones

4. **Performance**
   - Tiempo de carga < 3 segundos
   - Gráficos responsive
   - Widgets funcionales

---

## 📝 Uso Recomendado

### Para Analistas de Negocio:
1. Carga el dataset
2. Explora la sección de Churn por Variable
3. Identifica patrones en el análisis dinámico
4. Genera recomendaciones basadas en hallazgos

### Para Data Scientists:
1. Revisa las distribuciones de variables
2. Analiza correlaciones bivariadas
3. Identifica outliers y anomalías
4. Prepara dataset para modelado

### Para Gerentes:
1. Visualiza métricas clave
2. Entiende drivers de churn
3. Define estrategias de retención
4. Monitorea impacto de cambios

---

## 🚀 Despliegue en Streamlit Cloud

Para desplegar la aplicación de manera pública:

1. **Sube el repositorio a GitHub**
   ```bash
   git push origin main
   ```

2. **Conecta con Streamlit Cloud**
   - Visita https://share.streamlit.io
   - Selecciona tu repositorio
   - Configura el archivo: `app.py`

3. **Copia el link público**
   - La app estará disponible para acceso global

---

## 📚 Conceptos Aplicados

### Python
- Variables y tipos de datos
- Funciones personalizadas
- List comprehensions
- F-strings
- Diccionarios

### Programación Orientada a Objetos
- Clases y métodos
- Encapsulación
- Métodos de instancia
- Atributos

### Pandas
- DataFrames
- Selección y filtrado
- Groupby y agregaciones
- Manejo de datos faltantes
- Tipos de datos

### Visualización
- Matplotlib (figuras, estilos)
- Seaborn (gráficos estadísticos)
- Streamlit charts

---

## 🐛 Solución de Problemas

### Problema: "ModuleNotFoundError"
**Solución:** Instala todas las dependencias
```bash
pip install -r requirements.txt
```

### Problema: "Port 8501 already in use"
**Solución:** Especifica otro puerto
```bash
streamlit run app.py --server.port 8502
```

### Problema: Dataset no carga
**Solución:** Verifica que el archivo esté en el directorio correcto y sea un CSV válido

---

## 📞 Contacto y Soporte

- **Institución:** DIIC Institute
- **Especialización:** Python for Analytics
- **Docente:** MSc. Carlos Carrillo Villavicencio
- **Año:** 2024

---

## 📄 Licencia

Este proyecto es de código abierto bajo licencia MIT. Ver archivo LICENSE para más detalles.

---

## 🙏 Agradecimientos

- MSc. Carlos Carrillo Villavicencio por la dirección del curso
- DIIC Institute por la plataforma de aprendizaje
- Comunidad de Python y Streamlit

---

## 📊 Estadísticas del Proyecto

- **Líneas de Código:** ~700
- **Número de Funciones:** 12+
- **Número de Visualizaciones:** 50+
- **Tiempo de Desarrollo:** 15+ horas
- **Complejidad:** Intermedia-Alta

---

## 🔄 Versión y Changelog

### v1.0.0 (2024)
- ✅ Implementación completa de EDA
- ✅ 10 ítems de análisis
- ✅ Interfaz Streamlit
- ✅ Clase DataAnalyzer
- ✅ Documentación completa

---

**Última actualización:** Junio 2024

**Estado:** Producción ✅
