# EDA de inquilinos

Análisis exploratorio de la encuesta de vivienda compartida (`ds_inquilinos_ruido.csv`: 12,170 registros originales y 12,000 después de limpieza).

## Cómo ejecutar

```bash
python eda_inquilinos.py
```

## Hallazgos base

- Personas únicas tras limpieza: **12,000**
- Mediana de edad: **34 años**
- Mediana de presupuesto de renta: **$9,300 mensuales**
- Correlación edad–presupuesto: **0.17**

## Pregunta 21

¿Cuál es el presupuesto mediano de renta según el nivel educativo de los futuros inquilinos?

| Nivel educativo | Presupuesto mediano mensual |
|---|---:|
| Primaria | $8,000 |
| Secundaria | $9,000 |
| Universitaria | $10,000 |

Se observa una progresión ascendente de **$1,000 MXN** por nivel educativo (gráfica en `figuras/p21.png`).
