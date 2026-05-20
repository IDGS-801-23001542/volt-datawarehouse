import pandas as pd

entrada = "datos/volt_datos_crudos.csv"
salida = "datos/volt_datos_preprocesados.csv"

df = pd.read_csv(entrada)

# Estandarizar textos
columnas_texto = ["movimiento", "direccion", "sensor", "estado_robot"]
for columna in columnas_texto:
    df[columna] = df[columna].fillna("ninguno").astype(str).str.strip().str.lower()

# Validar rangos numéricos
df["distancia_cm"] = pd.to_numeric(df["distancia_cm"], errors="coerce").fillna(0)
df["bateria_porcentaje"] = pd.to_numeric(df["bateria_porcentaje"], errors="coerce").clip(0, 100)
df["duracion_segundos"] = pd.to_numeric(df["duracion_segundos"], errors="coerce").fillna(0)
df["errores_detectados"] = pd.to_numeric(df["errores_detectados"], errors="coerce").fillna(0).astype(int)

# Eliminar duplicados
df = df.drop_duplicates()

df.to_csv(salida, index=False)
print("Archivo preprocesado generado:", salida)
