"""Paso 5: con un índice, la base de datos busca sin recorrer toda la tabla."""
import sqlite3

from importar import importar


def plan(conexion):
    filas = conexion.execute("EXPLAIN QUERY PLAN SELECT * FROM partidas WHERE jugador = 'Zoe'").fetchall()
    return " ".join(fila[-1] for fila in filas)


def test_sin_indice_recorre_y_con_indice_busca(tmp_path):
    ruta = str(tmp_path / "partidas.db")
    importar("tabla.sql", ruta_bd=ruta)
    with sqlite3.connect(ruta) as conexion:
        assert plan(conexion).startswith("SCAN")
        conexion.execute("CREATE INDEX idx_jugador ON partidas(jugador)")
        assert plan(conexion).startswith("SEARCH")
