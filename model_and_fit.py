import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# 1. Carga de datos

df0 = pd.read_csv('geo_data_0.csv')
df1 = pd.read_csv('geo_data_1.csv')
df2 = pd.read_csv('geo_data_2.csv')



# Función maestra para entrenar y evaluar
def train_and_evaluate(df, region_name):
    # Separamos características y objetivo. Ignoramos la columna 'id'
    features = df.drop(['id', 'product'], axis=1)
    target = df['product']

    # División 75:25 (Entrenamiento y Validación)
    features_train, features_valid, target_train, target_valid = train_test_split(
        features, target, test_size=0.25, random_state=12345)

    # Entrenamiento con Regresión Lineal
    model = LinearRegression()
    model.fit(features_train, target_train)

    # Predicciones
    predictions = model.predict(features_valid)
    predictions = pd.Series(predictions, index=target_valid.index)

    # Cálculos de métricas
    mean_predicted_volume = predictions.mean()
    rmse = mean_squared_error(target_valid, predictions) ** 0.5

    print(f"--- {region_name} ---")
    print(f"Volumen medio predicho: {mean_predicted_volume:.2f} miles de barriles")
    print(f"RMSE: {rmse:.2f}")

    # Retornamos las predicciones y los valores reales
    return target_valid, predictions


print("\nRESULTADOS DE LOS MODELOS:")
target_valid_0, predictions_0 = train_and_evaluate(df0, "Región 0")
target_valid_1, predictions_1 = train_and_evaluate(df1, "Región 1")
target_valid_2, predictions_2 = train_and_evaluate(df2, "Región 2")
# Constantes del negocio
PRESUPUESTO = 100000000  # 100 millones de dólares
POZOS_A_ELEGIR = 200     # Los mejores pozos que se van a desarrollar
INGRESO_POR_UNIDAD = 4500 # 4,500 dólares por cada 1,000 barriles
PUNTOS_EXPLORACION = 500  # Pozos explorados inicialmente mediante bootstrapping

# Cálculo del volumen necesario para no perder dinero (Punto de Equilibrio)
# Costo por pozo = PRESUPUESTO / POZOS_A_ELEGIR (500,000 USD)
volumen_punto_equilibrio = PRESUPUESTO / (POZOS_A_ELEGIR * INGRESO_POR_UNIDAD)

print("\n--- MATEMÁTICAS DEL NEGOCIO ---")
print(f"Volumen promedio necesario por pozo para el punto de equilibrio: {volumen_punto_equilibrio:.2f} miles de barriles")


# 1. Función para calcular la ganancia real
def calcular_ganancia(target, predicciones, count):
    # Ordenamos las predicciones de mayor a menor
    predicciones_ordenadas = predicciones.sort_values(ascending=False)
    # Seleccionamos las respuestas reales correspondientes a los mejores prospectos
    seleccion_real = target[predicciones_ordenadas.index][:count]

    # Calculamos el ingreso total menos el presupuesto inicial
    ingreso = seleccion_real.sum() * INGRESO_POR_UNIDAD
    return ingreso - PRESUPUESTO


# 2. Función de Bootstrapping
def analizar_riesgos(target, predicciones, region_name):
    state = np.random.RandomState(12345)
    ganancias = []

    for i in range(1000):
        # Muestreamos 500 puntos con reemplazo
        target_subsample = target.sample(n=PUNTOS_EXPLORACION, replace=True, random_state=state)
        predicciones_subsample = predicciones[target_subsample.index]

        # Limpiamos los índices para evitar clones en Pandas
        target_subsample = target_subsample.reset_index(drop=True)
        predicciones_subsample = predicciones_subsample.reset_index(drop=True)

        # Calculamos la ganancia eligiendo los mejores 200 y guardamos
        ganancia = calcular_ganancia(target_subsample, predicciones_subsample, POZOS_A_ELEGIR)
        ganancias.append(ganancia)

    ganancias = pd.Series(ganancias)

    # Métricas
    ganancia_media = ganancias.mean()
    # Intervalo de confianza del 95% (2.5% inferior y 97.5% superior)
    limite_inferior = ganancias.quantile(0.025)
    limite_superior = ganancias.quantile(0.975)

    # Porcentaje de riesgo (casos donde la ganancia fue menor a 0)
    riesgo = (ganancias < 0).mean() * 100

    print(f"\n--- Análisis de Riesgos: {region_name} ---")
    print(f"Ganancia promedio estimada: ${ganancia_media:,.2f} USD")
    print(f"Intervalo de confianza 95%: (${limite_inferior:,.2f} USD a ${limite_superior:,.2f} USD)")
    print(f"Riesgo de pérdidas: {riesgo:.2f}%")


# 3. Ejecución Final
analizar_riesgos(target_valid_0, predictions_0, "Región 0")
analizar_riesgos(target_valid_1, predictions_1, "Región 1")
analizar_riesgos(target_valid_2, predictions_2, "Región 2")
