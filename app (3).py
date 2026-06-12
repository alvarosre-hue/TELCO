import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from io import StringIO
import warnings
warnings.filterwarnings('ignore')

# Configuración de la página
st.set_page_config(
    page_title="TelcoCustomerChurn EDA",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos personalizados
st.markdown("""
    <style>
    .main-header {
        color: #1f77b4;
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .sub-header {
        color: #2c3e50;
        font-size: 1.5rem;
        font-weight: bold;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# ==================== CLASE DataAnalyzer ====================
class DataAnalyzer:
    """Clase para análisis exploratorio de datos"""
    
    def __init__(self, df):
        self.df = df
        self.numeric_cols = self._get_numeric_columns()
        self.categorical_cols = self._get_categorical_columns()
    
    def _get_numeric_columns(self):
        """Obtiene columnas numéricas"""
        return self.df.select_dtypes(include=[np.number]).columns.tolist()
    
    def _get_categorical_columns(self):
        """Obtiene columnas categóricas"""
        return self.df.select_dtypes(include=['object']).columns.tolist()
    
    def get_variable_classification(self):
        """Clasifica las variables del dataset"""
        return {
            'Numéricas': self.numeric_cols,
            'Categóricas': self.categorical_cols
        }
    
    def get_descriptive_stats(self):
        """Obtiene estadísticas descriptivas"""
        return self.df.describe().round(2)
    
    def get_missing_values(self):
        """Calcula valores faltantes"""
        missing = self.df.isnull().sum()
        missing_percent = (missing / len(self.df)) * 100
        return pd.DataFrame({
            'Columna': missing.index,
            'Valores Faltantes': missing.values,
            'Porcentaje (%)': missing_percent.values
        }).query('`Valores Faltantes` > 0')
    
    def get_info_stats(self):
        """Información general del dataset"""
        buffer = StringIO()
        self.df.info(buf=buffer)
        return buffer.getvalue()
    
    def calculate_churn_rate(self, column=None):
        """Calcula tasa de churn"""
        if column is None:
            churn_counts = self.df['Churn'].value_counts()
            churn_pct = (churn_counts / len(self.df) * 100).round(2)
            return pd.DataFrame({
                'Estado': churn_counts.index,
                'Cantidad': churn_counts.values,
                'Porcentaje (%)': churn_pct.values
            })
        else:
            churn_analysis = self.df.groupby([column, 'Churn']).size().unstack(fill_value=0)
            churn_analysis['Total'] = churn_analysis.sum(axis=1)
            if 'Yes' in churn_analysis.columns:
                churn_analysis['Churn Rate (%)'] = (churn_analysis['Yes'] / churn_analysis['Total'] * 100).round(2)
            return churn_analysis


# ==================== FUNCIONES DE VISUALIZACIÓN ====================
def create_histogram(df, column, bins=30):
    """Crea histograma de variable numérica"""
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(df[column].dropna(), bins=bins, color='#1f77b4', edgecolor='black', alpha=0.7)
    ax.set_xlabel(column, fontsize=12, fontweight='bold')
    ax.set_ylabel('Frecuencia', fontsize=12, fontweight='bold')
    ax.set_title(f'Distribución de {column}', fontsize=14, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    return fig

def create_barplot(df, column):
    """Crea gráfico de barras para variable categórica"""
    fig, ax = plt.subplots(figsize=(10, 5))
    counts = df[column].value_counts()
    ax.bar(counts.index, counts.values, color='#2ca02c', edgecolor='black', alpha=0.7)
    ax.set_xlabel(column, fontsize=12, fontweight='bold')
    ax.set_ylabel('Frecuencia', fontsize=12, fontweight='bold')
    ax.set_title(f'Distribución de {column}', fontsize=14, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    return fig

def create_churn_comparison(df, column):
    """Crea comparación de churn por categoría"""
    fig, ax = plt.subplots(figsize=(10, 5))
    churn_data = df.groupby([column, 'Churn']).size().unstack(fill_value=0)
    churn_data.plot(kind='bar', ax=ax, color=['#2ca02c', '#d62728'], edgecolor='black', alpha=0.8)
    ax.set_xlabel(column, fontsize=12, fontweight='bold')
    ax.set_ylabel('Cantidad de Clientes', fontsize=12, fontweight='bold')
    ax.set_title(f'Churn vs {column}', fontsize=14, fontweight='bold')
    ax.legend(['No Churn', 'Churn'], loc='best')
    ax.grid(axis='y', alpha=0.3)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    return fig

def create_boxplot(df, numeric_col, categorical_col):
    """Crea boxplot para análisis bivariado"""
    fig, ax = plt.subplots(figsize=(10, 5))
    df.boxplot(column=numeric_col, by=categorical_col, ax=ax)
    ax.set_xlabel(categorical_col, fontsize=12, fontweight='bold')
    ax.set_ylabel(numeric_col, fontsize=12, fontweight='bold')
    ax.set_title(f'{numeric_col} por {categorical_col}', fontsize=14, fontweight='bold')
    plt.suptitle('')
    plt.tight_layout()
    return fig

# ==================== MÓDULOS DE LA APLICACIÓN ====================

def module_home():
    """Módulo Home - Presentación del proyecto"""
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.image("https://via.placeholder.com/200?text=DIIC", width=150)
    
    with col2:
        st.markdown("# 📊 Análisis Exploratorio - TelcoCustomerChurn")
        st.markdown("## Especialización en Python for Analytics")
    
    st.markdown("---")
    
    st.markdown("""
    ### 📋 Objetivo del Proyecto
    Este proyecto desarrolla una aplicación interactiva para realizar análisis exploratorio 
    de datos (EDA) sobre el dataset de fuga de clientes de una empresa de telecomunicaciones. 
    El objetivo es identificar patrones y causas asociadas a la deserción de clientes, 
    sin construir modelos predictivos, sino aplicando técnicas de análisis y visualización.
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("""
        ### 👤 Información del Autor
        **Nombre:** Estudiante DIIC  
        **Curso:** Especialización Python for Analytics  
        **Año:** 2024
        """)
    
    with col2:
        st.success("""
        ### 📚 Tecnologías Utilizadas
        - **Python** 3.8+
        - **Pandas** - Manipulación de datos
        - **NumPy** - Cálculos numéricos
        - **Streamlit** - Interfaz interactiva
        - **Matplotlib & Seaborn** - Visualización
        """)
    
    with col3:
        st.warning("""
        ### 📊 Dataset
        **TelcoCustomerChurn.csv**
        - 7,043 clientes
        - 21 variables
        - Enfoque: Análisis de deserción
        """)
    
    st.markdown("---")
    st.markdown("""
    ### 🎯 Contexto del Negocio
    Durante el último mes, la empresa incrementó su ratio de fuga de clientes en +0.5 puntos 
    porcentuales (2% → 2.5%). El costo de adquirir un nuevo cliente es **6-7 veces mayor** 
    que retener uno existente, por lo que es vital analizar los datos históricos para detectar 
    patrones de comportamiento y mejorar la retención.
    """)

def module_data_load():
    """Módulo 2 - Carga del dataset"""
    st.markdown("## 📁 Carga del Dataset")
    
    # Opción 1: Cargar archivo
    uploaded_file = st.file_uploader(
        "Selecciona el archivo CSV del dataset",
        type=["csv"],
        help="Carga el archivo TelcoCustomerChurn.csv"
    )
    
    df = None
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.success("✅ Archivo cargado correctamente")
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Total de Filas", df.shape[0])
            with col2:
                st.metric("Total de Columnas", df.shape[1])
            
            st.markdown("### Vista previa del dataset")
            st.dataframe(df.head(10), use_container_width=True)
            
            st.markdown("### Información del dataset")
            st.text(df.info())
            
            return df
        except Exception as e:
            st.error(f"❌ Error al cargar el archivo: {e}")
    else:
        st.info("👆 Carga un archivo CSV para comenzar el análisis")
    
    return df

def module_eda(df):
    """Módulo EDA - Análisis Exploratorio de Datos"""
    
    if df is None:
        st.warning("⚠️ Por favor, carga un dataset primero")
        return
    
    analyzer = DataAnalyzer(df)
    
    st.markdown("## 📈 Análisis Exploratorio de Datos (EDA)")
    
    # Crear tabs para organizar el análisis
    tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10 = st.tabs([
        "Info General",
        "Clasificación Variables",
        "Estadísticas",
        "Valores Faltantes",
        "Distribuciones",
        "Variables Categóricas",
        "Bivariado (Num-Cat)",
        "Bivariado (Cat-Cat)",
        "Análisis Dinámico",
        "Hallazgos Clave"
    ])
    
    # ===== TAB 1: Información General =====
    with tab1:
        st.markdown("### Ítem 1: Información General del Dataset")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Filas", df.shape[0])
        with col2:
            st.metric("Columnas", df.shape[1])
        with col3:
            st.metric("Memoria (MB)", df.memory_usage(deep=True).sum() / 1024**2)
        
        st.markdown("**Tipos de Datos:**")
        dtype_info = df.dtypes.astype(str)
        st.dataframe(dtype_info, use_container_width=True)
    
    # ===== TAB 2: Clasificación de Variables =====
    with tab2:
        st.markdown("### Ítem 2: Clasificación de Variables")
        
        classification = analyzer.get_variable_classification()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"**Variables Numéricas ({len(classification['Numéricas'])})**")
            st.write(classification['Numéricas'])
        
        with col2:
            st.markdown(f"**Variables Categóricas ({len(classification['Categóricas'])})**")
            st.write(classification['Categóricas'])
    
    # ===== TAB 3: Estadísticas Descriptivas =====
    with tab3:
        st.markdown("### Ítem 3: Estadísticas Descriptivas")
        
        stats = analyzer.get_descriptive_stats()
        st.markdown("**Resumen Estadístico de Variables Numéricas:**")
        st.dataframe(stats, use_container_width=True)
        
        st.markdown("""
        **Interpretación:**
        - **Mean (Media):** Valor promedio
        - **50% (Mediana):** Valor central
        - **Std (Desviación):** Dispersión de los datos
        - **Min/Max:** Valores mínimos y máximos
        """)
    
    # ===== TAB 4: Valores Faltantes =====
    with tab4:
        st.markdown("### Ítem 4: Análisis de Valores Faltantes")
        
        missing = analyzer.get_missing_values()
        
        if missing.empty:
            st.success("✅ No hay valores faltantes en el dataset")
        else:
            st.warning("⚠️ Se encontraron valores faltantes:")
            st.dataframe(missing, use_container_width=True)
        
        fig, ax = plt.subplots(figsize=(10, 4))
        missing_counts = df.isnull().sum()
        missing_counts = missing_counts[missing_counts > 0]
        if not missing_counts.empty:
            ax.barh(missing_counts.index, missing_counts.values, color='#d62728', alpha=0.7)
            ax.set_xlabel('Cantidad de Valores Faltantes')
            st.pyplot(fig)
    
    # ===== TAB 5: Distribuciones de Variables Numéricas =====
    with tab5:
        st.markdown("### Ítem 5: Distribución de Variables Numéricas")
        
        numeric_col = st.selectbox(
            "Selecciona una variable numérica",
            analyzer.numeric_cols,
            key="numeric_dist"
        )
        
        fig = create_histogram(df, numeric_col)
        st.pyplot(fig)
    
    # ===== TAB 6: Análisis de Variables Categóricas =====
    with tab6:
        st.markdown("### Ítem 6: Análisis de Variables Categóricas")
        
        cat_col = st.selectbox(
            "Selecciona una variable categórica",
            analyzer.categorical_cols,
            key="cat_analysis"
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"**Conteo de {cat_col}:**")
            counts = df[cat_col].value_counts()
            st.dataframe(counts)
        
        with col2:
            st.markdown(f"**Gráfico de {cat_col}:**")
            fig = create_barplot(df, cat_col)
            st.pyplot(fig)
        
        st.markdown(f"**Proporciones de {cat_col}:**")
        proportions = df[cat_col].value_counts(normalize=True) * 100
        st.bar_chart(proportions)
    
    # ===== TAB 7: Análisis Bivariado (Numérico vs Categórico) =====
    with tab7:
        st.markdown("### Ítem 7: Análisis Bivariado (Numérico vs Categórico)")
        
        col1, col2 = st.columns(2)
        
        with col1:
            numeric_col = st.selectbox(
                "Variable Numérica",
                analyzer.numeric_cols,
                key="bivar_num"
            )
        
        with col2:
            categorical_col = st.selectbox(
                "Variable Categórica",
                analyzer.categorical_cols,
                key="bivar_cat"
            )
        
        fig = create_boxplot(df, numeric_col, categorical_col)
        st.pyplot(fig)
    
    # ===== TAB 8: Análisis Bivariado (Categórico vs Categórico) =====
    with tab8:
        st.markdown("### Ítem 8: Análisis Bivariado (Categórico vs Categórico)")
        
        col1, col2 = st.columns(2)
        
        with col1:
            cat_col1 = st.selectbox(
                "Primera variable categórica",
                analyzer.categorical_cols,
                key="bivar_cat1"
            )
        
        with col2:
            cat_col2 = st.selectbox(
                "Segunda variable categórica",
                [col for col in analyzer.categorical_cols if col != cat_col1],
                key="bivar_cat2"
            )
        
        fig = create_barplot(df, cat_col1) if cat_col1 != cat_col2 else st.warning("Selecciona variables diferentes")
        
        # Tabla cruzada
        st.markdown(f"**Tabla Cruzada: {cat_col1} vs {cat_col2}**")
        crosstab = pd.crosstab(df[cat_col1], df[cat_col2], margins=True)
        st.dataframe(crosstab, use_container_width=True)
    
    # ===== TAB 9: Análisis Dinámico =====
    with tab9:
        st.markdown("### Ítem 9: Análisis Basado en Parámetros Seleccionados")
        
        analysis_type = st.radio(
            "Selecciona tipo de análisis:",
            ["Churn por Variable", "Comparación de Múltiples Variables"]
        )
        
        if analysis_type == "Churn por Variable":
            churn_column = st.selectbox(
                "Selecciona una variable para analizar Churn",
                [col for col in analyzer.categorical_cols if col != 'customerID'],
                key="churn_analysis"
            )
            
            fig = create_churn_comparison(df, churn_column)
            st.pyplot(fig)
            
            churn_table = analyzer.calculate_churn_rate(churn_column)
            st.markdown(f"**Tasa de Churn por {churn_column}:**")
            st.dataframe(churn_table, use_container_width=True)
        
        else:
            st.markdown("**Análisis de Múltiples Variables**")
            selected_cols = st.multiselect(
                "Selecciona variables a analizar",
                analyzer.categorical_cols,
                default=analyzer.categorical_cols[:2]
            )
            
            if selected_cols:
                for col in selected_cols:
                    st.markdown(f"#### {col}")
                    counts = df[col].value_counts()
                    st.bar_chart(counts)
    
    # ===== TAB 10: Hallazgos Clave =====
    with tab10:
        st.markdown("### Ítem 10: Hallazgos Clave")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            churn_rate = (df['Churn'] == 'Yes').sum() / len(df) * 100
            st.metric("Tasa de Churn (%)", f"{churn_rate:.2f}%")
        
        with col2:
            avg_tenure = df['tenure'].mean()
            st.metric("Meses Promedio (Tenure)", f"{avg_tenure:.1f}")
        
        with col3:
            avg_charges = df['MonthlyCharges'].mean()
            st.metric("Cargo Mensual Promedio ($)", f"{avg_charges:.2f}")
        
        st.markdown("---")
        st.markdown("""
        ### 🔍 Insights Principales Identificados:
        
        1. **Tendencia de Churn por Contrato:** Los clientes con contratos mes a mes presentan 
           mayor tasa de churn que aquellos con contratos anuales o bianuales.
        
        2. **Impacto del Tenure:** Existe una relación inversa entre el tiempo de permanencia 
           y la probabilidad de abandono. Clientes nuevos (primeros meses) presentan riesgo elevado.
        
        3. **Servicio de Internet:** Los clientes con Fiber Optic muestran tasas de churn 
           más altas que DSL.
        
        4. **Cargos Mensuales:** Clientes con cargos mensuales más altos tienen mayor probabilidad 
           de churn, especialmente sin servicios adicionales.
        
        5. **Servicios Adicionales:** Aquellos que contratan múltiples servicios (TechSupport, 
           OnlineSecurity, etc.) muestran menor propensión al abandono.
        """)

def main():
    """Función principal"""
    
    # Sidebar con navegación
    st.sidebar.markdown("# 📋 Menú Principal")
    module = st.sidebar.radio(
        "Selecciona un módulo:",
        ["🏠 Home", "📂 Cargar Dataset", "📊 Análisis EDA"],
        index=0
    )
    
    st.sidebar.markdown("---")
    
    # Información del proyecto
    st.sidebar.markdown("""
    ### ℹ️ Información del Proyecto
    **Especialización:** Python for Analytics  
    **Docente:** MSc. Carlos Carrillo Villavicencio  
    **Tecnologías:** Python, Pandas, Streamlit, Matplotlib, Seaborn
    """)
    
    # Ejecutar módulos
    if module == "🏠 Home":
        module_home()
    
    elif module == "📂 Cargar Dataset":
        df = module_data_load()
        if df is not None:
            st.session_state.df = df
    
    elif module == "📊 Análisis EDA":
        df = st.session_state.get('df', None)
        module_eda(df)

if __name__ == "__main__":
    main()
