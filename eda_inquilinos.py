"""EDA de inquilinos - Proyecto de la Práctica 2 / Reto 3."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent
FIGURAS = RAIZ / "figuras"
FIGURAS.mkdir(exist_ok=True)

crudos = pd.read_csv(RAIZ / "ds_inquilinos_ruido.csv", encoding="utf-8")
datos = crudos.copy()
datos.columns = datos.columns.str.strip().str.lower()
datos = datos.drop_duplicates().drop_duplicates(subset="id_inquilino")

FALTANTES = ["", "n/a", "?", "-", "sin dato"]
for col in datos.select_dtypes(include="object").columns:
    datos[col] = datos[col].str.strip().str.lower().replace({"sí": "si"}).replace(FALTANTES, pd.NA)

datos["horario"] = datos["horario"].replace({"ma√±ana": "mañana"})
datos["musica_tipo"] = datos["musica_tipo"].replace(
    {"reggaetón": "reggaeton", "regueton": "reggaeton", "clásica": "clasica", "salsa": pd.NA}
)
datos["nivel_educativo"] = datos["nivel_educativo"].replace({"maestria": pd.NA})
datos["presupuesto_renta"] = pd.to_numeric(datos["presupuesto_renta"].str.replace(r"[$,]", "", regex=True))
for col, (mn, mx) in {"edad": (18, 90), "presupuesto_renta": (1000, 50000), "horas_sueno": (3, 12)}.items():
    datos.loc[~datos[col].between(mn, mx), col] = pd.NA

print(f"Filas originales: {len(crudos):,}")
print(f"Filas limpias:    {len(datos):,}")
print(f"Mediana de edad:  {datos['edad'].median():.0f} años")
print(f"Mediana de renta: ${datos['presupuesto_renta'].median():,.0f}")
print(f"Correlacion edad-presupuesto: {datos['edad'].corr(datos['presupuesto_renta']):.2f}")

# Figura base: distribución de edad
plt.figure(figsize=(7, 4))
plt.hist(datos["edad"].dropna(), bins=range(18, 75, 4), color="#2E86AB", edgecolor="white")
plt.axvline(datos["edad"].median(), color="#D1495B", linewidth=2, label=f"Mediana: {datos['edad'].median():.0f}")
plt.title("Distribución de edad de los inquilinos")
plt.xlabel("Edad (años)")
plt.ylabel("Personas")
plt.legend()
plt.tight_layout()
plt.savefig(FIGURAS / "edad_histograma.png", dpi=150)
plt.close()

# Pregunta 21: Renta mediana según nivel educativo
orden_niveles = ["primaria", "secundaria", "universitaria"]
med_nivel = datos.groupby("nivel_educativo")["presupuesto_renta"].median().reindex(orden_niveles)
print("\nPregunta 21 - Presupuesto mediano de renta por nivel educativo:")
for niv, val in med_nivel.items():
    print(f"  {niv}: ${val:,.0f}")

plt.figure(figsize=(7, 4))
barras = plt.bar(med_nivel.index, med_nivel.values, color=["#6C91BF", "#2E86AB", "#1D4E89"])
plt.title("Pregunta 21: Renta mediana por nivel educativo")
plt.xlabel("Nivel educativo")
plt.ylabel("Presupuesto mediano (MXN/mes)")
for b, val in zip(barras, med_nivel.values):
    plt.text(b.get_x() + b.get_width() / 2, val + 180, f"${val:,.0f}", ha="center", va="bottom", fontsize=10)
plt.ylim(0, med_nivel.max() * 1.18)
plt.tight_layout()
plt.savefig(FIGURAS / "p21.png", dpi=150)
plt.close()
