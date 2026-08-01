# OilyGiant: Predicción y Análisis de Riesgos en Extracción de Petróleo 🛢️

## Descripción del Proyecto
Este proyecto fue desarrollado para la compañía de extracción de petróleo **OilyGiant**. El objetivo principal es identificar el lugar más rentable y seguro para abrir 200 pozos nuevos de petróleo, considerando un presupuesto inicial de 100 millones de dólares y un límite de riesgo de pérdida estricto del 2.5%.

A través del entrenamiento de modelos de Regresión Lineal y la aplicación de la técnica estadística de **Bootstrapping**, se analizaron tres regiones geológicas distintas para predecir el volumen de reservas, proyectar las ganancias potenciales y cuantificar los riesgos financieros.

## Herramientas y Tecnologías
* **Lenguaje:** Python
* **Librerías principales:** Pandas, NumPy, Scikit-Learn (LinearRegression, mean_squared_error)
* **Técnicas clave:** Modelado Predictivo, Bootstrapping, Análisis de Intervalos de Confianza, Evaluación de Riesgos Financieros.

## Metodología
1. **Preparación de Datos:** Exploración y limpieza de tres conjuntos de datos sintéticos representativos de tres regiones geológicas (100,000 observaciones cada uno).
2. **Entrenamiento de Modelos:** Entrenamiento de un modelo de regresión lineal para cada región, evaluando su precisión mediante la métrica RMSE (Raíz del Error Cuadrático Medio).
3. **Matemáticas del Negocio:** Cálculo del punto de equilibrio (break-even point) para determinar el volumen mínimo necesario para que un pozo sea rentable (111.11 miles de barriles).
4. **Bootstrapping y Análisis de Riesgos:** Simulación de 1,000 escenarios de extracción para estimar la distribución de ganancias, el intervalo de confianza del 95% y la probabilidad real de obtener pérdidas financieras.

## Resultados Clave
Ninguna de las tres regiones posee un volumen promedio lo suficientemente alto para ser rentable mediante perforación aleatoria. El uso del modelo predictivo fue esencial para filtrar los mejores candidatos.

* **Región 0:** Riesgo de pérdida del 6.90% (Rechazada)
* **Región 2:** Riesgo de pérdida del 7.60% (Rechazada)
* **Región 1:** Riesgo de pérdida del **1.50%** (Aprobada)

**Conclusión:** 
A pesar de que la **Región 1** tiene el menor volumen de petróleo en promedio (68.73 miles de barriles), su modelo predictivo demostró una precisión excepcional (RMSE de 0.89). Esta precisión permitió seleccionar con gran exactitud los pozos más rentables, logrando la ganancia promedio estimada más alta (**$4,560,451.06 USD**) y siendo la única región capaz de mantener el riesgo de pérdida financiera por debajo del umbral del 2.5% estipulado por el negocio. 

## Estructura del Repositorio
* `geo_data_0.csv`, `geo_data_1.csv`, `geo_data_2.csv`: Conjuntos de datos originales de las tres regiones geológicas.
* `model_and_fit.py`: Script con todo el código: carga de datos, entrenamiento de modelos, matemáticas del negocio y análisis de riesgos mediante bootstrapping.
* `README.md`: Resumen y hallazgos principales del proyecto.

## Cómo ejecutar este proyecto
1. Clona este repositorio: `git clone https://github.com/carabagiioo/petroleo_OilyGiant.git`
2. Asegúrate de tener instaladas las dependencias: `pip install pandas numpy scikit-learn`
3. Ejecuta el script: `python model_and_fit.py`
