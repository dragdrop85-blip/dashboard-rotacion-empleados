
# ======================================================
# TAREA 4 - DASHBOARD DE ROTACIÓN DE EMPLEADOS
# IBM HR ANALYTICS - EMPLOYEE ATTRITION
# ======================================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind

# ------------------------------------------------------
# 1. CONFIGURACIÓN GENERAL
# ------------------------------------------------------

st.set_page_config(
    page_title="Dashboard de Rotación de Empleados",
    page_icon="📊",
    layout="wide"
)

sns.set_theme(style="whitegrid")

# ------------------------------------------------------
# 2. CARGA DE DATOS
# ------------------------------------------------------

@st.cache_data
def cargar_datos():
    return pd.read_csv("dataset.csv")

try:
    df = cargar_datos()
except FileNotFoundError:
    st.error(
        "No se encontró dataset.csv. "
        "Verifica que esté en la misma carpeta que app.py."
    )
    st.stop()

# ------------------------------------------------------
# 3. TÍTULO
# ------------------------------------------------------

st.title("📊 Dashboard de Rotación de Empleados")

st.subheader(
    "IBM HR Analytics - Employee Attrition & Performance"
)

st.write(
    "Análisis interactivo de las características de los "
    "empleados y su relación con la rotación laboral."
)

st.divider()

# ------------------------------------------------------
# 4. FILTROS INTERACTIVOS
# ------------------------------------------------------

st.sidebar.header("⚙️ Filtros del análisis")

# Filtro por departamento
departamentos = ["Todos"] + sorted(
    df["Department"].dropna().unique().tolist()
)

departamento = st.sidebar.selectbox(
    "Selecciona un departamento:",
    departamentos
)

# Filtro por rotación
rotaciones = ["Todos"] + sorted(
    df["Attrition"].dropna().unique().tolist()
)

rotacion = st.sidebar.selectbox(
    "Situación del empleado:",
    rotaciones
)

# Filtro numérico por edad
edad_min = int(df["Age"].min())
edad_max = int(df["Age"].max())

rango_edad = st.sidebar.slider(
    "Selecciona el rango de edad:",
    min_value=edad_min,
    max_value=edad_max,
    value=(edad_min, edad_max)
)

# ------------------------------------------------------
# 5. APLICAR FILTROS
# ------------------------------------------------------

df_filtrado = df.copy()

if departamento != "Todos":
    df_filtrado = df_filtrado[
        df_filtrado["Department"] == departamento
    ]

if rotacion != "Todos":
    df_filtrado = df_filtrado[
        df_filtrado["Attrition"] == rotacion
    ]

df_filtrado = df_filtrado[
    (df_filtrado["Age"] >= rango_edad[0]) &
    (df_filtrado["Age"] <= rango_edad[1])
]

# ------------------------------------------------------
# 6. EXPLORACIÓN DE DATOS Y MÉTRICAS
# ------------------------------------------------------

st.header("1. Exploración de datos")

st.write(
    "Indicadores calculados según los filtros seleccionados."
)

col1, col2, col3 = st.columns(3)

cantidad = len(df_filtrado)

media = df_filtrado["MonthlyIncome"].mean()

desviacion = df_filtrado["MonthlyIncome"].std()

col1.metric(
    "Total de empleados",
    f"{cantidad:,}"
)

col2.metric(
    "Ingreso mensual promedio",
    f"{media:,.2f}" if pd.notna(media) else "Sin datos"
)

col3.metric(
    "Desviación estándar de ingresos",
    f"{desviacion:,.2f}" if pd.notna(desviacion) else "Sin datos"
)

st.subheader("Tabla de empleados")

st.dataframe(
    df_filtrado,
    use_container_width=True,
    hide_index=True
)

# ------------------------------------------------------
# 7. VISUALIZACIONES
# ------------------------------------------------------

st.header("2. Visualizaciones")

if df_filtrado.empty:

    st.warning(
        "No hay empleados que coincidan con los filtros "
        "seleccionados. Modifica los filtros para visualizar "
        "los resultados."
    )

else:

    # GRÁFICO 1: FRECUENCIA DE ROTACIÓN

    st.subheader(
        "Gráfico 1. Cantidad de empleados según su rotación"
    )

    fig1, ax1 = plt.subplots(figsize=(8, 5))

    frecuencias = (
        df_filtrado["Attrition"]
        .value_counts()
        .reindex(["No", "Yes"], fill_value=0)
    )

    sns.barplot(
        x=frecuencias.index,
        y=frecuencias.values,
        hue=frecuencias.index,
        palette=["#0072B2", "#D55E00"],
        legend=False,
        ax=ax1
    )

    ax1.set_xticks([0, 1])
    ax1.set_xticklabels(["Permanecieron", "Abandonaron"])
    ax1.set_xlabel("Situación del empleado")
    ax1.set_ylabel("Cantidad de empleados")
    ax1.set_title("Empleados según su situación laboral")

    for i, valor in enumerate(frecuencias.values):
        ax1.text(i, valor + 2, str(valor), ha="center")

    st.pyplot(fig1)
    plt.close(fig1)

    # GRÁFICO 2: EXPERIENCIA Y ANTIGÜEDAD

    st.subheader(
        "Gráfico 2. Experiencia laboral y antigüedad en la empresa"
    )

    fig2, ax2 = plt.subplots(figsize=(9, 5))

    sns.scatterplot(
        data=df_filtrado,
        x="TotalWorkingYears",
        y="YearsAtCompany",
        hue="Attrition",
        palette={"No": "#0072B2", "Yes": "#D55E00"},
        alpha=0.65,
        ax=ax2
    )

    ax2.set_title(
        "Relación entre experiencia laboral y permanencia"
    )

    ax2.set_xlabel("Experiencia laboral total (años)")
    ax2.set_ylabel("Antigüedad en la empresa (años)")

    ax2.legend(
        title="Rotación",
        labels=["Permanecieron", "Abandonaron"]
    )

    st.pyplot(fig2)
    plt.close(fig2)

    # GRÁFICO 3: DISTRIBUCIÓN DE INGRESOS

    st.subheader(
        "Gráfico 3. Distribución de los ingresos mensuales"
    )

    fig3, ax3 = plt.subplots(figsize=(9, 5))

    sns.boxplot(
        data=df_filtrado,
        x="MonthlyIncome",
        color="skyblue",
        ax=ax3
    )

    ax3.set_title(
        "Distribución de ingresos y posibles valores atípicos"
    )

    ax3.set_xlabel("Ingreso mensual")
    ax3.set_ylabel("Empleados")

    st.pyplot(fig3)
    plt.close(fig3)

# ------------------------------------------------------
# 8. VALIDACIÓN ESTADÍSTICA
# ------------------------------------------------------

st.header("3. Validación estadística")

st.subheader(
    "Prueba t de Student: comparación de ingresos mensuales"
)

st.write(
    "En la Tarea 3 se compararon los ingresos mensuales "
    "de los empleados que abandonaron la empresa con los "
    "de quienes permanecieron."
)

# Se conserva la prueba original sobre todo el dataset
grupo_si = df[df["Attrition"] == "Yes"]["MonthlyIncome"]
grupo_no = df[df["Attrition"] == "No"]["MonthlyIncome"]

resultado = ttest_ind(
    grupo_si,
    grupo_no,
    equal_var=False
)

col1, col2 = st.columns(2)

col1.metric(
    "Ingreso promedio: abandonaron",
    f"{grupo_si.mean():,.2f}"
)

col2.metric(
    "Ingreso promedio: permanecieron",
    f"{grupo_no.mean():,.2f}"
)

st.write(f"**Estadístico t:** {resultado.statistic:.4f}")

st.write(f"**Valor p:** {resultado.pvalue:.3e}")

if resultado.pvalue < 0.05:

    st.success(
        "Interpretación: Existe evidencia estadística de que "
        "los ingresos mensuales promedio son diferentes entre "
        "los empleados que abandonaron la empresa y quienes "
        "permanecieron. En este dataset, el ingreso promedio "
        "fue menor entre quienes se fueron."
    )

else:

    st.info(
        "No se encontró evidencia estadística suficiente "
        "para afirmar que los ingresos promedio son diferentes."
    )

st.caption(
    "La comparación corresponde al conjunto de datos completo, "
    "sin aplicar los filtros del dashboard. Una diferencia "
    "estadística no demuestra que el ingreso sea la causa "
    "de la rotación."
)

# ------------------------------------------------------
# 9. HALLAZGOS Y NARRATIVA ANALÍTICA
# ------------------------------------------------------

st.header("4. Hallazgos y recomendaciones")

st.subheader("¿Qué analicé?")

st.write("""
Se analizó el conjunto de datos IBM HR Analytics - Employee
Attrition & Performance, que contiene información de 1.470
empleados y 35 variables relacionadas con sus características
personales y laborales. Entre ellas se encuentran la edad,
el departamento, los ingresos mensuales, la experiencia
laboral, la antigüedad en la empresa y la satisfacción laboral.
El propósito fue comprender mejor las características de los
empleados y explorar las diferencias entre quienes permanecieron
en la organización y quienes decidieron abandonarla.
""")

st.subheader("¿Qué encontré?")

st.write("""
Se identificó una relación entre la experiencia laboral total
y los años de antigüedad en la empresa. También se observaron
posibles valores atípicos en los ingresos mensuales, lo que
refleja diferencias salariales entre los empleados. Finalmente,
la comparación de los dos grupos mostró que quienes abandonaron
la organización tenían un ingreso mensual promedio de 4.787,09,
mientras que quienes permanecieron tenían un promedio de
6.832,74.
""")

st.subheader("¿Qué significa?")

st.write("""
Estos resultados permiten reconocer que los empleados tienen
trayectorias laborales y condiciones económicas diferentes.
La relación entre experiencia y antigüedad ayuda a comprender
la permanencia de los trabajadores. Por otra parte, las
diferencias salariales encontradas sugieren que la remuneración
merece atención al estudiar la rotación. Sin embargo, no se
puede afirmar que un ingreso menor sea la causa directa de
abandonar la empresa, ya que también pueden intervenir otros
aspectos como el cargo, el ambiente laboral, las oportunidades
de crecimiento y la satisfacción.
""")

st.subheader("¿Qué recomendaría?")

st.write("""
Se recomienda que el área de gestión humana revise las
condiciones salariales y las oportunidades de desarrollo
profesional, especialmente para los grupos de empleados que
presenten mayor rotación. También sería conveniente estudiar
la satisfacción laboral, las condiciones de trabajo y las
posibilidades de ascenso. Finalmente, se recomienda utilizar
estos resultados como una herramienta de apoyo para tomar
decisiones y continuar investigando las características
relacionadas con la permanencia de los empleados, evitando
tomar decisiones basadas en una sola variable.
""")

# ------------------------------------------------------
# 10. INFORMACIÓN FINAL
# ------------------------------------------------------

st.divider()

st.caption(
    "Proyecto académico - Tarea 4 | "
    "IBM HR Analytics - Employee Attrition & Performance"
)
