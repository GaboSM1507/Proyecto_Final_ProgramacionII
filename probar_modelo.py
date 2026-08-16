#___En este archivo probamos el modelo de machine learning____#
import sys
sys.path.insert(0, "src")

import pandas as pd
from api.cliente_api import ClienteAPI
from modelos.modelo_ml import ModeloML

df_turismo = pd.read_csv("data/processed/turismo.csv")

cliente_api = ClienteAPI()
df_clima = cliente_api.obtener_clima_mensual(
    fecha_inicio="2019-01-01",
    fecha_fin="2025-12-31"
)

modelo_ml = ModeloML()
df_combinado = modelo_ml.combinar_turismo_clima(df_turismo, df_clima)
X, y_log = modelo_ml.preparar_datos(df_combinado)
X_train, X_test, y_train, y_test = modelo_ml.dividir_datos(X, y_log)

resultados = modelo_ml.ejecutar_benchmarking(X_train, X_test, y_train, y_test)
print(resultados.to_string(index=False))

print("\nMejor modelo:", modelo_ml.mejor_modelo_nombre)
print("Predicción Alemania, enero, 21.5°C ->", modelo_ml.predecir("alemania", 1, 21.5))