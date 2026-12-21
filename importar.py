"""Sesión 24 · Del CSV a la tabla.

Crea la base de datos partidas.db con la tabla del archivo .sql que se indique
y mete en ella, una a una, las líneas de partidas.csv.

    python importar.py tabla.sql
"""
import os
import sqlite3
import sys

BD = "partidas.db"
CSV = "partidas.csv"


def importar(tabla_sql: str, ruta_csv: str = CSV, ruta_bd: str = BD):
    """Crea la tabla y la llena. Devuelve (filas guardadas, lista de rechazos)."""
    if os.path.exists(ruta_bd):
        os.remove(ruta_bd)                       # empezamos siempre de cero
    conexion = sqlite3.connect(ruta_bd)
    with open(tabla_sql, encoding="utf-8") as f:
        conexion.executescript(f.read())

    guardadas, rechazos = 0, []
    with open(ruta_csv, encoding="utf-8") as f:
        next(f)                                  # la cabecera no es una partida
        for numero, linea in enumerate(f, start=2):
            campos = linea.rstrip("\n").split(";")
            if len(campos) != 4:
                # Ni siquiera es una fila de 4 columnas: lo descarta nuestro programa.
                rechazos.append((numero, "el programa", f"{len(campos)} campo(s) en vez de 4"))
                continue
            try:
                conexion.execute("INSERT INTO partidas VALUES (?, ?, ?, ?)", campos)
                guardadas += 1
            except sqlite3.Error as error:
                # Es una fila, pero la base de datos no la acepta.
                rechazos.append((numero, "la base de datos", str(error)))
    conexion.commit()
    conexion.close()
    return guardadas, rechazos


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    guardadas, rechazos = importar(sys.argv[1])
    print(f"Filas guardadas en {BD}: {guardadas}")
    print(f"Líneas rechazadas: {len(rechazos)}")
    for numero, quien, motivo in rechazos:
        print(f"  línea {numero:>3} · la rechaza {quien}: {motivo}")
