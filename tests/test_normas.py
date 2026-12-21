"""Paso 3: la tabla con normas rechaza lo que no es una partida."""
import sqlite3

import pytest

from importar import importar


@pytest.fixture
def bd(tmp_path):
    ruta = str(tmp_path / "partidas.db")
    importar("tabla.sql", ruta_bd=ruta)
    return ruta


def test_195_validas_y_5_rechazadas(tmp_path):
    guardadas, rechazos = importar("tabla.sql", ruta_bd=str(tmp_path / "p.db"))
    assert guardadas == 195
    assert [numero for numero, _, _ in rechazos] == [19, 60, 101, 142, 183]


def test_dos_las_rechaza_la_base_de_datos(tmp_path):
    _, rechazos = importar("tabla.sql", ruta_bd=str(tmp_path / "p.db"))
    assert [n for n, quien, _ in rechazos if quien == "la base de datos"] == [60, 183]


@pytest.mark.parametrize("fila", [
    ("Ana", 12000, "2026-12-21", 300),   # puntos fuera de rango
    ("Ana", -1, "2026-12-21", 300),      # puntos negativos
    ("Ana", "abc", "2026-12-21", 300),   # puntos que no son un número
    ("Ana", 100, "2026-11-31", 300),     # fecha que no existe
    ("", 100, "2026-12-21", 300),        # jugador vacío
    ("Ana", 100, "2026-12-21", 0),       # duración 0
])
def test_la_tabla_rechaza_lo_que_incumple_las_normas(bd, fila):
    with sqlite3.connect(bd) as conexion, pytest.raises(sqlite3.IntegrityError):
        conexion.execute("INSERT INTO partidas VALUES (?, ?, ?, ?)", fila)


def test_una_partida_valida_entra(bd):
    with sqlite3.connect(bd) as conexion:
        conexion.execute("INSERT INTO partidas VALUES ('Ana', 100, '2026-12-21', 300)")
