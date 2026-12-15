"""Rutas del proyecto, para que funcionen igual desde cualquier notebook o script."""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

RAW = RAIZ / "data" / "raw"
PROCESSED = RAIZ / "data" / "processed"
FIGURAS = RAIZ / "figuras"
SQL = RAIZ / "sql"
