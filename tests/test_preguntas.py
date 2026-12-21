"""Paso 4: las preguntas en SQL dan las mismas respuestas que la sesión 23."""
import sqlite3

import pytest

from importar import importar


@pytest.fixture
def bd(tmp_path):
    ruta = str(tmp_path / "partidas.db")
    importar("tabla.sql", ruta_bd=ruta)
    return ruta


def preguntar(ruta, consulta):
    with sqlite3.connect(ruta) as conexion:
        return conexion.execute(consulta).fetchall()


def test_record(bd):
    assert preguntar(bd, "SELECT jugador, puntos FROM partidas ORDER BY puntos DESC LIMIT 1") == [("Íñigo", 9996)]


def test_partidas_de_zoe(bd):
    assert preguntar(bd, "SELECT COUNT(*) FROM partidas WHERE jugador = 'Zoe'") == [(12,)]


def test_media(bd):
    assert round(preguntar(bd, "SELECT AVG(puntos) FROM partidas")[0][0], 1) == 5427.5


def test_top_5(bd):
    top = preguntar(bd, "SELECT jugador FROM partidas ORDER BY puntos DESC LIMIT 5")
    assert [j for (j,) in top] == ["Íñigo", "Begoña", "Álvaro", "Paula", "Lucía"]


def test_quien_juega_mas(bd):
    assert preguntar(bd, "SELECT jugador, COUNT(*) AS n FROM partidas GROUP BY jugador ORDER BY n DESC LIMIT 1") == [("Paula", 24)]
