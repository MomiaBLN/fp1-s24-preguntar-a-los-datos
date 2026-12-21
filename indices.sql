-- ¿Cómo busca la base de datos las partidas de Zoe?
EXPLAIN QUERY PLAN SELECT * FROM partidas WHERE jugador = 'Zoe';

-- Un índice: la base de datos organiza los jugadores para no recorrer toda la tabla.
CREATE INDEX IF NOT EXISTS idx_jugador ON partidas(jugador);

-- ¿Y ahora?
EXPLAIN QUERY PLAN SELECT * FROM partidas WHERE jugador = 'Zoe';
