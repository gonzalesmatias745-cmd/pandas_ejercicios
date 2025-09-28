import pandas as pd
import matplotlib.pyplot as plt

# Datos simples de ventas
ventas = {
    "Mes": ["Enero", "Febrero", "Marzo", "Abril"],
    "Ventas": [200, 250, 300, 280]
}
df = pd.DataFrame(ventas)

# Media móvil como pronóstico
df["Pronostico"] = df["Ventas"].rolling(2).mean()

print(df)

# Gráfico
df.plot(x="Mes", y=["Ventas", "Pronostico"], marker="o")
plt.show()
