-- La tabla de partidas, con las normas de la partida escritas en la propia tabla.
-- STRICT: un valor que no es del tipo de la columna se rechaza.
-- CHECK: cada fila tiene que cumplir la condición o no entra.
CREATE TABLE partidas (
    jugador  TEXT    NOT NULL CHECK (jugador <> ''),
    puntos   INTEGER NOT NULL CHECK (puntos BETWEEN 0 AND 9999),
    fecha    TEXT    NOT NULL CHECK (date(fecha) IS fecha),
    duracion INTEGER NOT NULL CHECK (duracion > 0)
) STRICT;
