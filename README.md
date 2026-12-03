# Dashboard de Rotación de Empleados – IBM HR Analytics

## Información académica

- **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD).
- **Curso:** PROGRAMACIÓN PARA EL ANÁLISIS DE DATOS.
- **Estudiante:** Efren Ordoñez Joyas.
- **Grupo:** 203008069_28.
- **Andres Felipe Solis Pino.**
- **Fecha:** 16 de febrero de 2026.

## Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado con Python y Streamlit, basado en el conjunto de datos IBM HR Analytics – Employee Attrition & Performance.

El objetivo es analizar la rotación de empleados de una organización, explorar las características laborales y salariales de los trabajadores e identificar patrones que permitan comprender las diferencias entre quienes permanecen en la empresa y quienes deciden abandonarla.

## Objetivos

- Analizar la información relacionada con la rotación de empleados.
- Explorar la relación entre experiencia laboral y antigüedad en la empresa.
- Identificar posibles valores atípicos en los ingresos mensuales.
- Comparar los ingresos promedio según la condición de rotación.
- Presentar los resultados mediante visualizaciones interactivas.

## Tecnologías utilizadas

- Python.
- Streamlit.
- Pandas.
- Matplotlib.
- Seaborn.
- SciPy.
- GitHub.

## Principales hallazgos del análisis

1. Se identificó una relación positiva entre los años de experiencia laboral total y los años de permanencia en la empresa.
2. Se observaron posibles valores atípicos en la variable MonthlyIncome (ingreso mensual).
3. Se encontraron diferencias en los ingresos promedio entre los empleados que abandonaron la organización y quienes permanecieron.
4. La prueba t de Welch presentó un valor p aproximado de 4.43 × 10⁻¹³, lo que evidencia una diferencia estadísticamente significativa entre los ingresos promedio de ambos grupos.

Estos resultados muestran asociaciones y diferencias estadísticas, pero no demuestran por sí mismos relaciones de causalidad.

## Dashboard publicado

La aplicación interactiva puede consultarse en el siguiente enlace:

[Dashboard de Rotación de Empleados – Streamlit](https://dashboard-rotacion-empleados-jspba4jo4dydcpgmygcxam.streamlit.app/)

## Estructura del repositorio

- `app.py`: código fuente de la aplicación Streamlit.
- `dataset.csv`: conjunto de datos utilizado para el análisis.
- `requirements.txt`: dependencias necesarias para ejecutar el proyecto.
- `README.md`: documentación del proyecto.

## Ejecución local

Para ejecutar el dashboard en un entorno local, sigue estos pasos:

1. Clonar el repositorio:

   `git clone https://github.com/dragdrop85-blip/dashboard-rotacion-empleados.git`

2. Ingresar a la carpeta:

   `cd dashboard-rotacion-empleados`

3. Instalar las dependencias:

   `pip install -r requirements.txt`

4. Ejecutar la aplicación:

   `streamlit run app.py`

## Conclusión

El desarrollo de este dashboard permitió aplicar técnicas de análisis exploratorio de datos, estadística descriptiva y validación de hipótesis. La visualización interactiva facilita la interpretación de los
