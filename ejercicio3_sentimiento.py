import pandas as pd

# Datos simples
tweets = {
    "Tweet": [
        "Me encanta este producto",
        "El servicio es terrible",
        "Es aceptable"
    ],
    "Sentimiento": ["Positivo","Negativo","Neutro"]
}
df = pd.DataFrame(tweets)

print(df)

# Conteo por sentimiento
print(df["Sentimiento"].value_counts())
