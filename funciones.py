"""Funciones que se repiten en varios notebooks."""

from pathlib import Path

import pandas as pd


def resumen_columnas(df):
    """Devuelve una fila por columna: tipo, nulos, valores distintos y un ejemplo."""
    return pd.DataFrame(
        {
            "tipo": df.dtypes.astype(str),
            "nulos": df.isna().sum(),
            "nulos_pct": (df.isna().mean() * 100).round(1),
            "distintos": df.nunique(),
            "ejemplo": [
                df[col].dropna().iloc[0] if df[col].notna().any() else None
                for col in df.columns
            ],
        }
    )


def leer_consultas(ruta):
    """Lee un fichero .sql y devuelve una lista de pares (título, consulta).

    El título es el último comentario que hay antes de cada consulta.
    """
    consultas = []
    titulo, lineas = "", []
    for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
        if linea.strip().startswith("--"):
            titulo = linea.strip().removeprefix("--").strip()
        elif linea.strip():
            lineas.append(linea)
            if linea.rstrip().endswith(";"):
                consultas.append((titulo, "\n".join(lineas)))
                lineas = []
    return consultas


def comprobar_calidad(ruta, conexion):
    """Ejecuta las comprobaciones de un fichero .sql: cada una debe devolver 0 filas."""
    resultados = []
    for titulo, consulta in leer_consultas(ruta):
        filas = len(pd.read_sql(consulta, conexion))
        resultados.append(
            {"comprobacion": titulo, "filas": filas, "correcta": filas == 0}
        )
    return pd.DataFrame(resultados)
