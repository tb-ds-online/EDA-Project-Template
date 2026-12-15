# EDA · Título del proyecto

> Plantilla del Project Break I. Rellenad cada apartado y borrad esta nota y los textos en cursiva.

*Una o dos frases: qué pregunta respondéis y qué habéis encontrado.*

## La pregunta

*Qué queréis saber, a quién le sirve y qué decisión podría tomar con la respuesta.*

## Lo que hemos encontrado

*Tres mensajes, con el dato que respalda cada uno y vuestro mejor gráfico.*

## Los datos

*Fuente, periodo y qué representa una fila. El detalle está en [data/README.md](data/README.md).*

## Cómo reproducirlo

Hace falta tener [uv](https://docs.astral.sh/uv/) instalado.

```bash
git clone https://github.com/usuario/EDA_Tematica.git
cd EDA_Tematica
uv sync
```

Después, abrid la carpeta `notebooks/`, elegid el kernel de `.venv` y ejecutadlos en este orden:

1. `01_limpieza.ipynb`
2. `02a_analisis.ipynb` y los demás notebooks `02`
3. `03_conclusiones.ipynb`

## Estructura

```text
├── notebooks/
│   ├── 01_limpieza.ipynb      # lee data/raw y guarda en data/processed
│   ├── 02a_analisis.ipynb     # análisis, un notebook por persona
│   └── 03_conclusiones.ipynb  # versión final
├── src/eda/
│   ├── funciones.py           # funciones que se repiten
│   └── rutas.py               # rutas del proyecto
├── sql/                       # comprobaciones de calidad
├── data/
│   ├── README.md              # ficha del dato
│   ├── raw/                   # datos originales, no se modifican
│   └── processed/             # datos limpios
├── docs/
│   ├── HIPOTESIS.md           # hipótesis, escritas antes del análisis
│   └── AI_LOG.md              # registro de uso de IA
├── figuras/                   # gráficos exportados
└── informe/                   # informe.pdf y presentacion.pdf
```

## Límites

*Qué no se puede afirmar con estos datos.*

## Equipo

*Nombres con enlace a vuestro GitHub y, si queréis, a LinkedIn.*
