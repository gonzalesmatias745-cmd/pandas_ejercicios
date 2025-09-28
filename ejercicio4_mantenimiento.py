import pandas as pd

# Datos simples de sensores
datos = {
    "Día": range(1,6),
    "Vibracion": [10,12,15,18,20],
    "Temperatura": [70,72,75,85,90]
}
df = pd.DataFrame(datos)

# Definir falla cuando pasa umbral
df["Falla"] = (df["Vibracion"]>16) | (df["Temperatura"]>80)

print(df)
