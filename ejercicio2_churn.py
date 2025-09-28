import pandas as pd

# Datos simples
clientes = {
    "Cliente": ["A","B","C","D","E"],
    "Edad": [23,40,35,50,28],
    "Uso_servicio": [5,25,12,30,7],
    "Churn": [0,1,0,1,0]
}
df = pd.DataFrame(clientes)

# Agrupamos para ver patrones
print(df.groupby("Churn")[["Edad","Uso_servicio"]].mean())
